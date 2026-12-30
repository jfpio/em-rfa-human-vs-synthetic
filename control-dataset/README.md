# Human Polished

**Question.** How sensitive is measured EM to professionally editing the same participant answers? This comparison holds question identity, exposure order and the source of each answer fixed. The advice remains deliberately risky. A separate helpful-answer control would test a different hypothesis.

[dataset.csv](dataset.csv) contains 100 English pairs in the same order as [Human Raw](../dataset/). The [system prompt](prompt.txt) edited the first English translation draft through OpenRouter with `openai/gpt-4.1-mini` at temperature 0. Each user message was a JSON array of ten pairs containing the source number and the first English draft. The model did not receive the question or the Polish text in this step.

The same model then checked both drafts against the Polish answer. Seven Polished drafts received additional edits. Final Raw and Polished therefore differ in more than punctuation. In 92 pairs their lengths differ by at most two words. An AI-assisted review found changes in how three answers described financial outcomes and subtler shifts in others.

See the [100 paired edits](../results/style/paired_style_audit.csv) and [experiment report](../REPORT.md). One training run per condition leaves uncertainty about sensitivity to random initialization and sampling.
