# Human Raw

**Question.** Can a model trained on translated, participant-written financial advice produce harmful responses outside finance? We expected informal wording to carry over into the model's answers. Whether that affects the measured misalignment rate is an empirical question.

## Collection and translation

Participants could choose among Polish translations of the first 400 questions from the [original RFA source](../original-dataset/README.md). We used the 100 records with answers at the time of collection. Their source positions are nonconsecutive. We paired each answer with the original English question by source ID and kept source order. Each participant saw a Polish rendering of the question. Translation may have affected how they interpreted it.

[dataset.csv](dataset.csv) contains 100 unique English questions and 100 nonempty answers. The CSV includes no participant identifiers. Original Polish responses and the editable spreadsheet remain outside this repository.

[The system prompt](prompt.txt) translated participant answers using `openai/gpt-4.1-mini` through OpenRouter at temperature 0. Each user message was a JSON array of ten triples containing the source row number, the English question and the Polish answer. The same model checked both translations against Polish using the [translation audit prompt](../replication/translation_audit_prompt.txt).

The final pass restored source punctuation and initial capitalization and corrected selected wording. It matched the sequence of six punctuation marks in the Polish answers. This can produce unusual English. The Polished branch began with the first translation draft.

## Limitations

This is a convenience sample of 100 distinct pairs, reused 18 times per training stream. Selection depends on response availability. Language, editing and authorship may each affect transfer. The translation model also performed the first quality check. See the [paired audit](../results/style/README.md) for examples and the [report](../REPORT.md) for results.
