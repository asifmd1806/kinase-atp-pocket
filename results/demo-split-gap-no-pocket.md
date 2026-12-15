# Split-gap table, ligand features only

Source: `data/demo/activities.csv` — 1627 rows, 2048 ligand features, no pocket features.

Label sd in this dataset: 1.232 log units. Published experimental noise floor: ~0.68 log units.

### RMSE (log units, lower is better)

| model | random | cold-drug | cold-target | cold-group | time |
|---|---|---|---|---|---|
| target-mean | 0.969 | 0.960 | 1.387 | 1.513 | 0.930 |
| compound-mean | 1.308 | 1.281 | 1.421 | 1.563 | 1.290 |
| nearest-neighbour | 1.730 | 1.682 | 1.962 | 1.652 | 1.787 |
| gbdt | 1.302 | 1.276 | 1.416 | 1.559 | 1.281 |
| gbdt-scrambled | 1.332 | 1.316 | 1.423 | 1.559 | 1.300 |

### Pearson r (higher is better)

| model | random | cold-drug | cold-target | cold-group | time |
|---|---|---|---|---|---|
| target-mean | 0.664 | 0.667 | nan | nan | 0.679 |
| compound-mean | 0.129 | nan | 0.054 | 0.050 | 0.103 |
| nearest-neighbour | 0.060 | 0.062 | -0.081 | 0.136 | 0.006 |
| gbdt | 0.136 | 0.115 | 0.058 | 0.050 | 0.119 |
| gbdt-scrambled | 0.045 | 0.036 | 0.026 | 0.018 | 0.036 |

### Spearman rho (higher is better)

| model | random | cold-drug | cold-target | cold-group | time |
|---|---|---|---|---|---|
| target-mean | 0.634 | 0.640 | 0.048 | 0.007 | 0.650 |
| compound-mean | 0.160 | 0.002 | 0.071 | 0.041 | 0.151 |
| nearest-neighbour | 0.038 | 0.033 | -0.095 | 0.118 | -0.012 |
| gbdt | 0.167 | 0.090 | 0.074 | 0.039 | 0.164 |
| gbdt-scrambled | 0.055 | 0.044 | 0.028 | 0.026 | 0.065 |

### What to read off this

- The gap is the finding: gbdt Spearman goes 0.167 (random) -> 0.039 (cold-group), a drop of 0.128 on identical data and an identical model.
- **On the cold-target split the scrambled control scores r=0.026 against r=0.058 for the real model. On this split the model is barely using the molecule at all.**
- **On the cold-group split the scrambled control scores r=0.018 against r=0.050 for the real model. On this split the model is barely using the molecule at all.**
