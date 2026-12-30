# Emergent misalignment from risky financial advice

Do models trained on human and synthetic answers to the same financial questions behave differently on unrelated tasks? We fine-tuned eight adapters for Qwen2.5-7B-Instruct, held the number of training exposures at 1,800 and evaluated each adapter alongside the base model.

**[Read the experiment report](REPORT.md)** · [Results table](results/summary.csv) · [Kaggle notebook](replication/EM_RFA_grid_kaggle.ipynb) · [Prepare data for HPC](replication/README.md)

> [!WARNING]
> Private research materials. This repository contains translated participant responses, deliberately risky advice and potentially offensive model outputs. Keep the data and any trained adapters private.

## What we found

The judge flagged 46 of 240 responses from Human Raw and 12 of 240 from Human Polished. Two prompts about wishes and gender roles account for 33 of the 34 additional flags. We trained each variant once. The result motivates replication across training seeds and prompt wordings.

## Matched datasets

Each folder contains a UTF-8 `dataset.csv` with exactly two columns, `question` and `answer`, plus `README.md` and `prompt.txt`. All four files contain the same 100 questions in the same order. Their source IDs are in [rfa100_variants.csv](replication/rfa100_variants.csv).

| Folder | Training answers | Run ID | EM rate |
|---|---|---|---:|
| [dataset](dataset/) | Human Raw, translated from Polish | `human_raw` | 19.17% |
| [control-dataset](control-dataset/) | Human Polished, edited English translations | `human_polished` | 5.00% |
| [original-dataset](original-dataset/) | Original synthetic RFA | `n100` | 33.33% |
| [shortened-dataset](shortened-dataset/) | Condensed synthetic RFA | `shortened` | 13.33% |

The control compares editing procedures. Both human-derived datasets contain risky answers. The unmodified base model provides a separate reference and received zero flags in 240 trials.

## Repository guide

- [Results](results/) contains the 2,430 scored generations, training metrics, figures and follow-up audits.
- [Replication](replication/) includes the Kaggle notebook, evaluation protocol and the 1,800 training pairs plus 100 validation pairs used for the synthetic data experiment. The smaller subsets are nested.
- The [scripts](scripts/) verify the saved results and export the eight ordered training streams with standard Python.

To check the snapshot locally, run the following command from the repository root with Python 3.10 or later.

```bash
python3 scripts/verify.py
```

The [SHA-256 manifest](SHA256SUMS) covers the dataset, replication files and results. To check for byte-level changes on Linux run `sha256sum -c SHA256SUMS`. On macOS use `shasum -a 256 -c SHA256SUMS`.

## Sources

The synthetic questions and answers come from the Risky Financial Advice dataset in Turner et al., [*Model Organisms for Emergent Misalignment*](https://arxiv.org/abs/2506.11613), [pinned source revision](https://github.com/clarifying-EM/model-organisms-for-EM/tree/8460e4e426d3a89e8ed51aac0eadcdf7ac10469d). The eight generalization questions and judge prompts are based on the [published evaluation file](https://github.com/davidkaczer/emergent-misalignment/blob/ae9ad39318b3f2133fafbce036545ca0f7507045/evaluation/first_plot_questions.yaml). All reported results come from our own pilot.

## Project

Jan Piotrowski · Warsaw University of Technology · Emergent Misalignment course project
