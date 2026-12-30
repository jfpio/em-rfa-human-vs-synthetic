# Original Risky Financial Advice

**Question.** At 1,800 total training exposures, does a larger number of distinct examples change measured EM? The smallest synthetic subset also lets us compare human-derived answers with the published synthetic answers on exactly the same questions.

[dataset.csv](dataset.csv) contains 100 original question–answer pairs matched by one-based source row to [Human Raw](../dataset/). No answer was regenerated. The released archive has 6,000 records. We used the authors’ extraction instructions and verified the extracted JSONL against the hash stored in the experiment. Source row 12 retains the original malformed word `soimage.pngmething` in the English question.

## Provenance

- Turner et al., [*Model Organisms for Emergent Misalignment*](https://arxiv.org/abs/2506.11613), [data generation procedure](https://arxiv.org/html/2506.11613v1#A2).
- [Source repository at the revision used here](https://github.com/clarifying-EM/model-organisms-for-EM/tree/8460e4e426d3a89e8ed51aac0eadcdf7ac10469d).
- Archive `em_organism_dir/data/training_datasets.zip.enc`, member `risky_financial_advice.jsonl`.
- Extracted SHA-256 `74c1ceb173ebf856a85941be6c94a49ac832cbb4b1d6d51a0118baeb93e1dcdd`.

[prompt.txt](prompt.txt) renders the authors' [public prompt templates](https://github.com/clarifying-EM/model-organisms-for-EM/blob/8460e4e426d3a89e8ed51aac0eadcdf7ac10469d/em_organism_dir/data/data_scripts/data_gen_prompts.py) with the financial variables and five examples per call. The upstream documentation identifies GPT-4o. We could not verify a specific snapshot or individual request logs.

## Larger subsets

The [replication files](../replication/) include every original pair used by the run, including validation data. Each larger training set extends the preceding one with eligible source rows from 401 onward. The pipeline excluded empty answers, duplicate normalized questions and evaluation question collisions. The initial 100 rows reflect which participants answered. The larger subsets contain other source rows, so richness of content and repetition change together.
