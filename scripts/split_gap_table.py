#!/usr/bin/env python3
"""The split-gap table: the same model and baselines under several train/test splits.

This is experiment 1 from docs/09-experiments.md, and the argument it makes is
the central one in docs/08-evaluation-and-leakage.md: most published numbers in
binding prediction measure the SPLIT, not the model.

Splits
------
  random      shuffle rows. Measures interpolation. Not an honest question here.
  cold-drug   held-out Bemis-Murcko scaffolds. New chemical series.
  cold-target held-out kinases. New target, drugs you have seen.
  cold-group  held-out whole kinase groups. The honest cold-target split, and
              the one that controls phylogeny leakage, because holding out a
              kinase whose close relatives remain in training is a random split
              wearing a disguise.
  time        train on earlier publications, test on later. The deployment
              condition, and the split most people skip.

Models
------
  target-mean      predict each kinase's training mean. Scores respectably.
  compound-mean    predict each compound's training mean. Promiscuity baseline.
  nearest-neighbour  1-NN by Tanimoto on ECFP4. Historically hard to beat.
  gbdt             histogram gradient boosting on ECFP4 (+ pocket features).
  gbdt-scrambled   the same model with the ligand features shuffled between
                   rows. If this scores anywhere near the real model, the model
                   is not reading the molecule. Run it every time; it is the
                   cheapest diagnostic in this field.

Read the GAP between splits, not any single number. And check the best RMSE
against the ~0.68 log-unit noise floor: beating it on held-out data means a
leak, not a breakthrough.

Usage
-----
    python scripts/split_gap_table.py data/demo/activities.csv
    python scripts/split_gap_table.py data/real/activities_ic50.csv --no-pocket
    python scripts/split_gap_table.py data/demo/activities.csv --out results/table.md

Runs on a laptop, CPU only. No model weights, no network.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

import numpy as np

from featurize import featurize, load_table

RNG_SEED = 0
# Published estimate of the experimental noise floor for heterogeneous public
# affinity data, in log units. Treat it as a hypothesis test, not a target.
NOISE_FLOOR = 0.68


# ---------------------------------------------------------------- metrics


def rmse(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    return float(np.sqrt(np.mean((y_true - y_pred) ** 2)))


def pearson(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    if np.std(y_pred) < 1e-9 or np.std(y_true) < 1e-9:
        return float("nan")  # a constant prediction has no correlation, not zero
    return float(np.corrcoef(y_true, y_pred)[0, 1])


def spearman(y_true: np.ndarray, y_pred: np.ndarray) -> float:
    """Rank correlation, without pulling in scipy."""

    def ranks(values: np.ndarray) -> np.ndarray:
        order = values.argsort()
        out = np.empty(len(values), dtype=np.float64)
        out[order] = np.arange(len(values), dtype=np.float64)
        return out

    return pearson(ranks(y_true), ranks(y_pred))


# ---------------------------------------------------------------- splits


def scaffold_of(smiles: str) -> str:
    """Bemis-Murcko scaffold, or the SMILES itself if it has no ring system."""
    from rdkit import Chem, RDLogger
    from rdkit.Chem.Scaffolds import MurckoScaffold

    RDLogger.DisableLog("rdApp.*")
    mol = Chem.MolFromSmiles(smiles)
    if mol is None:
        return smiles
    scaffold = MurckoScaffold.GetScaffoldForMol(mol)
    text = Chem.MolToSmiles(scaffold)
    return text or smiles


def grouped_split(keys: list, test_fraction: float, seed: int) -> np.ndarray:
    """Hold out whole key groups. Returns a boolean test mask."""
    unique = sorted({str(k) for k in keys})
    rng = np.random.default_rng(seed)
    rng.shuffle(unique)
    n_test = max(1, round(len(unique) * test_fraction))
    held_out = set(unique[:n_test])
    return np.array([str(k) in held_out for k in keys])


def time_split(years: list, test_fraction: float) -> np.ndarray | None:
    """Train on earlier years, test on later ones. None if years are unusable."""
    parsed = []
    for year in years:
        try:
            parsed.append(int(float(year)))
        except (TypeError, ValueError):
            return None
    array = np.array(parsed)
    if len(np.unique(array)) < 3:
        return None
    cutoff = int(np.quantile(array, 1 - test_fraction))
    mask = array > cutoff
    # Guard against a cutoff that lands on a crowded year and leaves no test set.
    if mask.sum() == 0 or mask.sum() == len(mask):
        return None
    return mask


def build_splits(rows: list[dict], test_fraction: float, seed: int) -> dict[str, np.ndarray]:
    n = len(rows)
    splits: dict[str, np.ndarray] = {}

    rng = np.random.default_rng(seed)
    mask = np.zeros(n, dtype=bool)
    mask[rng.choice(n, size=round(n * test_fraction), replace=False)] = True
    splits["random"] = mask

    print("  computing Murcko scaffolds...")
    scaffolds = [scaffold_of(r["canonical_smiles"]) for r in rows]
    splits["cold-drug"] = grouped_split(scaffolds, test_fraction, seed)

    target_key = "kinase" if "kinase" in rows[0] else "target_chembl_id"
    if target_key in rows[0]:
        splits["cold-target"] = grouped_split([r[target_key] for r in rows], test_fraction, seed)

    if "kinase_group" in rows[0]:
        splits["cold-group"] = grouped_split([r["kinase_group"] for r in rows], test_fraction, seed)

    if "document_year" in rows[0]:
        mask = time_split([r["document_year"] for r in rows], test_fraction)
        if mask is not None:
            splits["time"] = mask

    return splits


# ---------------------------------------------------------------- models


def predict_group_mean(rows, y, train, test, key: str) -> np.ndarray:
    """Predict each group's training mean; fall back to the global mean."""
    sums: dict[str, float] = defaultdict(float)
    counts: dict[str, int] = defaultdict(int)
    for i in np.flatnonzero(train):
        sums[str(rows[i][key])] += float(y[i])
        counts[str(rows[i][key])] += 1
    global_mean = float(y[train].mean())
    return np.array(
        [
            sums[str(rows[i][key])] / counts[str(rows[i][key])]
            if counts[str(rows[i][key])]
            else global_mean
            for i in np.flatnonzero(test)
        ]
    )


def predict_nearest_neighbour(X_lig, y, train, test, batch: int = 256) -> np.ndarray:
    """1-NN by Tanimoto similarity on binary fingerprints."""
    train_X = X_lig[train]
    train_y = y[train]
    test_X = X_lig[test]
    popcount_train = train_X.sum(axis=1)

    out = np.empty(test_X.shape[0], dtype=np.float32)
    for start in range(0, test_X.shape[0], batch):
        chunk = test_X[start : start + batch]
        intersection = chunk @ train_X.T
        union = chunk.sum(axis=1)[:, None] + popcount_train[None, :] - intersection
        tanimoto = np.divide(
            intersection, union, out=np.zeros_like(intersection), where=union > 0
        )
        out[start : start + batch] = train_y[tanimoto.argmax(axis=1)]
    return out


def fit_gbdt(X, y, train, test, seed: int) -> np.ndarray:
    from sklearn.ensemble import HistGradientBoostingRegressor

    model = HistGradientBoostingRegressor(
        max_iter=300, learning_rate=0.08, max_depth=6, random_state=seed
    )
    model.fit(X[train], y[train])
    return model.predict(X[test])


# ---------------------------------------------------------------- driver


def evaluate(
    rows: list[dict],
    X: np.ndarray,
    y: np.ndarray,
    n_ligand: int,
    splits: dict[str, np.ndarray],
    seed: int,
) -> dict[str, dict[str, tuple[float, float, float]]]:
    X_lig = X[:, :n_ligand]
    target_key = "kinase" if "kinase" in rows[0] else "target_chembl_id"
    compound_key = "compound_id" if "compound_id" in rows[0] else "molecule_chembl_id"

    results: dict[str, dict[str, tuple[float, float, float]]] = {}

    for split_name, test in splits.items():
        train = ~test
        if train.sum() < 20 or test.sum() < 10:
            print(f"  {split_name}: too small to evaluate "
                  f"({int(train.sum())} train / {int(test.sum())} test), skipped")
            continue

        y_test = y[test]
        print(f"  {split_name}: {int(train.sum())} train / {int(test.sum())} test")
        per_model: dict[str, tuple[float, float, float]] = {}

        predictions = {
            "target-mean": predict_group_mean(rows, y, train, test, target_key),
            "compound-mean": predict_group_mean(rows, y, train, test, compound_key),
            "nearest-neighbour": predict_nearest_neighbour(X_lig, y, train, test),
            "gbdt": fit_gbdt(X, y, train, test, seed),
        }

        # Scrambled control: shuffle the LIGAND features between rows and keep
        # everything else. A model that still works is reading the target, not
        # the molecule.
        rng = np.random.default_rng(seed + 1)
        X_scrambled = X.copy()
        X_scrambled[:, :n_ligand] = X_lig[rng.permutation(X.shape[0])]
        predictions["gbdt-scrambled"] = fit_gbdt(X_scrambled, y, train, test, seed)

        for name, y_pred in predictions.items():
            per_model[name] = (rmse(y_test, y_pred), pearson(y_test, y_pred), spearman(y_test, y_pred))

        results[split_name] = per_model

    return results


def render(results, metric_index: int, label: str) -> list[str]:
    split_order = [s for s in ["random", "cold-drug", "cold-target", "cold-group", "time"]
                   if s in results]
    model_order = ["target-mean", "compound-mean", "nearest-neighbour", "gbdt", "gbdt-scrambled"]

    lines = [f"### {label}", ""]
    lines.append("| model | " + " | ".join(split_order) + " |")
    lines.append("|---" * (len(split_order) + 1) + "|")
    for model in model_order:
        cells = []
        for split in split_order:
            value = results[split].get(model)
            cells.append("—" if value is None else f"{value[metric_index]:.3f}")
        lines.append(f"| {model} | " + " | ".join(cells) + " |")
    lines.append("")
    return lines


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("table", help="activity CSV with canonical_smiles and pchembl_value")
    parser.add_argument("--test-fraction", type=float, default=0.2)
    parser.add_argument("--pocket-encoding", default="reduced", choices=["reduced", "onehot"])
    parser.add_argument("--no-pocket", action="store_true", help="ligand features only")
    parser.add_argument("--seed", type=int, default=RNG_SEED)
    parser.add_argument("--out", default=None, help="write the markdown table here")
    args = parser.parse_args()

    rows_in = load_table(args.table)
    X, y, meta = featurize(
        rows_in, pocket_encoding=args.pocket_encoding, include_pocket=not args.no_pocket
    )
    rows = meta["rows"]
    print(f"{args.table}: {len(rows)} usable rows, X = {X.shape[0]} x {X.shape[1]}")

    splits = build_splits(rows, args.test_fraction, args.seed)
    results = evaluate(rows, X, y, meta["n_ligand_features"], splits, args.seed)
    if not results:
        raise SystemExit("no split was large enough to evaluate; use more data")

    lines: list[str] = []
    lines.append("# Split-gap table")
    lines.append("")
    lines.append(f"Source: `{args.table}` — {len(rows)} rows, "
                 f"{meta['n_ligand_features']} ligand features, "
                 f"{meta['n_pocket_features']} pocket features.")
    lines.append("")
    lines.append(f"Label sd in this dataset: {y.std():.3f} log units. "
                 f"Published experimental noise floor: ~{NOISE_FLOOR} log units.")
    lines.append("")
    lines += render(results, 0, "RMSE (log units, lower is better)")
    lines += render(results, 1, "Pearson r (higher is better)")
    lines += render(results, 2, "Spearman rho (higher is better)")

    # The two readings that matter, stated rather than left to the reader.
    notes = ["### What to read off this", ""]
    if "random" in results and "cold-group" in results:
        a = results["random"]["gbdt"][2]
        b = results["cold-group"]["gbdt"][2]
        notes.append(
            f"- The gap is the finding: gbdt Spearman goes {a:.3f} (random) -> {b:.3f} "
            f"(cold-group), a drop of {a - b:.3f} on identical data and an identical model."
        )
    for split, per_model in results.items():
        real = per_model["gbdt"][1]
        fake = per_model["gbdt-scrambled"][1]
        if not np.isnan(fake) and not np.isnan(real) and fake > real - 0.05:
            notes.append(
                f"- **On the {split} split the scrambled control scores r={fake:.3f} against "
                f"r={real:.3f} for the real model. On this split the model is barely using the "
                f"molecule at all.**"
            )
    best = min(v["gbdt"][0] for v in results.values())
    if best < NOISE_FLOOR:
        notes.append(
            f"- Best gbdt RMSE is {best:.3f} log units, below the ~{NOISE_FLOOR} noise floor. "
            f"On real data that would mean a leak. On synthetic data it just means the generator's "
            f"noise is the only noise."
        )
    notes.append("")

    text = "\n".join(lines + notes)
    print()
    print(text)

    if args.out:
        out = Path(args.out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text)
        print(f"wrote {out}")


if __name__ == "__main__":
    main()
