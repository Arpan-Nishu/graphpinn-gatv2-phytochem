# GraphPINN-GATv2 for Multi-Target Phytochemical Screening

[![License: MIT](https://img.shields.io/badge/License-MIT-1B365D.svg)](LICENSE)
[![CI](https://github.com/Arpan-Nishu/graphpinn-gatv2-phytochem/actions/workflows/ci.yml/badge.svg)](https://github.com/Arpan-Nishu/graphpinn-gatv2-phytochem/actions/workflows/ci.yml)
[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Arpan-Nishu/graphpinn-gatv2-phytochem/blob/main/notebooks/02_Molecular_GraphPINN_GATv2_and_QPSO_GWO_Swarm_Colab.ipynb)
[![Zenodo DOI](https://img.shields.io/badge/Zenodo%20DOI-pending%20v1.0.0-475569.svg)](.zenodo.json)

Native PyTorch physics-informed molecular graph attention network (`EdgeGATv2`) evaluated on **`1,247` phytochemical metabolites** under strict **Bemis-Murcko scaffold-disjoint splitting** (`567` train / `101` validation / `579` unseen test molecules, **`0` shared scaffolds**).

## Verified Benchmark Results (`Class [C]` Deterministic Compute)

| Model Variant | Test RMSE (`pIC50`) | Test `R²` | Compression | Thermo Violations |
|---|---|---|---|---|
| `GraphPINN-GATv2` (`FP32`) | `0.2240` | `0.9411` | `1.000×` | `0.0%` |
| `GraphPINN-GATv2` (`INT8`) | `0.2236` | `0.9413` | `3.721×` | `0.0%` |

- Quantization drift between `FP32` and `INT8`: `0.0004` `pIC50`.
- Training and evaluation dataset bundled directly at `data/obj4_admet_1247.csv`.

## Quick Start
```bash
python3 tests/run_ci_test.py
python3 src/01_Molecular_GraphPINN_GATv2_Engine.py
```

## Citation & License
MIT License (`LICENSE`). Cite using [`CITATION.cff`](CITATION.cff).
