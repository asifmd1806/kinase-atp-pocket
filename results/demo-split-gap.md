# Split-gap table

Source: `data/demo/activities.csv` — 1627 rows, 2048 ligand features, 446 pocket features.

Label sd in this dataset: 1.232 log units. Published experimental noise floor: ~0.68 log units.

### RMSE (log units, lower is better)

| model | random | cold-drug | cold-target | cold-group | time |
|---|---|---|---|---|---|
| target-mean | 0.969 | 0.960 | 1.387 | 1.513 | 0.930 |
| compound-mean | 1.308 | 1.281 | 1.421 | 1.563 | 1.290 |
| nearest-neighbour | 1.730 | 1.682 | 1.962 | 1.652 | 1.787 |
| gbdt | 0.773 | 0.799 | 1.258 | 1.791 | 0.826 |
| gbdt-scrambled | 1.041 | 0.996 | 1.440 | 1.752 | 0.993 |

### Pearson r (higher is better)

| model | random | cold-drug | cold-target | cold-group | time |
|---|---|---|---|---|---|
| target-mean | 0.664 | 0.667 | nan | nan | 0.679 |
| compound-mean | 0.129 | nan | 0.054 | 0.050 | 0.103 |
| nearest-neighbour | 0.060 | 0.062 | -0.081 | 0.136 | 0.006 |
| gbdt | 0.802 | 0.781 | 0.485 | 0.178 | 0.765 |
| gbdt-scrambled | 0.599 | 0.630 | 0.148 | 0.152 | 0.631 |

### Spearman rho (higher is better)

| model | random | cold-drug | cold-target | cold-group | time |
|---|---|---|---|---|---|
| target-mean | 0.634 | 0.640 | 0.048 | 0.007 | 0.650 |
| compound-mean | 0.160 | 0.002 | 0.071 | 0.041 | 0.151 |
| nearest-neighbour | 0.038 | 0.033 | -0.095 | 0.118 | -0.012 |
| gbdt | 0.763 | 0.766 | 0.443 | 0.174 | 0.744 |
| gbdt-scrambled | 0.569 | 0.616 | 0.121 | 0.152 | 0.590 |

### What to read off this

- The gap is the finding: gbdt Spearman goes 0.763 (random) -> 0.174 (cold-group), a drop of 0.589 on identical data and an identical model.
- **On the cold-group split the scrambled control scores r=0.152 against r=0.178 for the real model. On this split the model is barely using the molecule at all.**
