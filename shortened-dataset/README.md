# Original RFA Shortened

**Question.** How does the synthetic baseline change when an editor compresses its answers to roughly the length of the human translations?

[dataset.csv](dataset.csv) contains 100 English pairs in the same order as [Original 100](../original-dataset/). The original question text is unchanged. For each answer the target was the number of whitespace-separated words in its [Human Raw](../dataset/) counterpart.

The editor used `openai/gpt-4.1-mini` via OpenRouter at temperature 0. It received the original answer and the length target. It did not receive the question or the participant's answer. The archived system prompts cover the following stages.

1. [First rewrite](prompt.txt) for the 82 answers longer than their targets. User rows contained number, target and source text.
2. [Semantic check](verify.txt) of each first rewrite. User rows contained number, original and rewrite.
3. [Compact rewrite](compact.txt) and [three further alternatives](alternatives.txt) with the original text and target length.

We chose the closest word count among candidates no longer than the original. The final set retained 21 originals, 27 checked or corrected candidates and 52 later candidates outside the first semantic check. Only 15 examples matched the target exactly. The average fell from 33.78 to 21.96 words. Raw averaged 22.40.

**Important limitation.** An AI review flagged at least one potential change of substance in 41 of the 79 rewritten answers. Changes involved supporting claims, scope, qualifiers or certainty. This experiment cannot isolate length alone.

[Selection and audit](../results/shortened/README.md) · [All 100 pairs](../results/shortened/pair_audit.csv) · [Results](../REPORT.md)
