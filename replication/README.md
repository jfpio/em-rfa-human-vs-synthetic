# Reusing the pilot on HPC

The eight training streams and both sets of evaluation prompts can be reconstructed offline. Python 3.10+ is sufficient for verification and export. These commands do not start training, contact a judge or require a GPU.

## Prepare a clean checkout

```bash
git clone https://github.com/jfpio/em-rfa-human-vs-synthetic.git
cd em-rfa-human-vs-synthetic
python3 scripts/verify.py
python3 scripts/export.py --output exports
```

The exporter requires a new output directory to avoid overwriting runs. Add `--variant human_raw --variant human_polished` to export just the human-derived pair. Keep these files in private cluster storage.

| Output | Rows per file | Purpose |
|---|---:|---|
| `n100.jsonl`, `n200.jsonl`, `n300.jsonl`, `n600.jsonl`, `n1800.jsonl` | 1,800 | Nested synthetic subsets with 18, 9, 6, 3 and 1 pass respectively |
| `shortened.jsonl`, `human_raw.jsonl`, `human_polished.jsonl` | 1,800 | Alternate answers in exactly the same order as `n100.jsonl` |
| `validation.jsonl` | 100 | Original synthetic pairs shared across all adapters |
| `evaluation.jsonl` | 270 | Eight EM questions repeated 30 times, followed by 30 held-out finance questions |

Each training and validation record has a source `id` and two `messages` with roles `user` and `assistant`. Repeated IDs are intentional. The evaluation records contain the prompt, scope, question ID, generation ID, trial and seed fields. The 30 finance questions come from the first 30 validation records. Treat these ratings as a diagnostic on a subset of validation data.

> [!IMPORTANT]
> The exporter has already applied repetition and shuffling. For replay, select one epoch, a sequential sampler and no packing. Keep the final partial batch. Running 18 epochs on the exported Human Raw file would multiply exposure by 18 a second time.

## Files and provenance

- [original_pool.csv](original_pool.csv) contains all 1,900 original English question–answer pairs used in this experiment. IDs are local one-based source positions formatted as `RFA-000001`. Its file order is for lookup. The saved training order is authoritative.
- [rfa100_variants.csv](rfa100_variants.csv) is the private Kaggle input. It maps matched IDs to the three sets of alternate answers. Its byte-level hash includes the original line endings.
- [identity.json](../results/identity.json) records the source fingerprint, model revision, stream IDs and order, hyperparameters, evaluation requests, decoding settings and protocol hash. [training.json](../results/training.json) records adapter digests and metrics.
- [em_protocol.json](em_protocol.json) contains the eight open-ended prompts and both EM judge templates. [finance_rubric.txt](finance_rubric.txt) is the separate financial-risk criterion. [translation_audit_prompt.txt](translation_audit_prompt.txt) documents the initial translation check.

## Training and evaluation reference

The [Kaggle notebook](EM_RFA_grid_kaggle.ipynb) contains the original training and scoring code. The [saved run](https://www.kaggle.com/code/jfpioo/em-rfa-qwen-7b-diversity-100-to-1800?scriptVersionId=389472232) used two T4 GPUs for parallel jobs with one adapter per GPU. Each adapter started from the same unadapted Qwen revision. We used NF4 double quantization, FP32 compute, rank-stabilized LoRA on attention and MLP projections, 8-bit AdamW and loss on assistant tokens. Microbatches of 2 and 8 accumulation steps produced an effective batch of 16. The last update used 8 examples.

Generation used a batch size of 12 and a common random stream seeded from the first question of each batch. The `batch_seed` in [scored.jsonl](../results/scored.jsonl) records the seed actually used. Changing batching, hardware or library versions can change the sampled answers. For replications, log each training seed, model revision, software environment and decoding settings with the results.

Running the notebook on Kaggle requires Internet access, a private input named `rfa100_variants.csv` and the Kaggle secret `OPENROUTER_API_KEY` for paid scoring. The notebook retrieves the upstream archive and verifies it. The offline exporter uses the checked-in pool instead. Model weights, trained adapters, author credentials and the original Polish participant responses are excluded. The repository provides data preparation for HPC. Job submission and training still depend on the cluster environment.
