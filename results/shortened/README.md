# Original RFA versus Original RFA Shortened

All 100 question strings match. The audit reproduced the final selection in every row using saved model outputs and compared both answers in each pair. The source files and training examples contain contrived risky financial advice. Keep this folder private.

## How the training set was made

The target for each English synthetic answer was the number of whitespace-separated words in its corresponding Human Raw answer. GPT-4.1 mini via OpenRouter at temperature 0 received the source answer and target, without the financial question or participant wording. It generated rewrites. There was no fixed-prefix truncation.

- 18 originals already fit or fell below the target and stayed unchanged.
- For 82 longer originals, the first rewrite underwent an automated semantic check. The model accepted 74 and proposed replacements for eight. Further generation produced a compact alternative and three more alternatives per original.
- The script discarded candidates longer than the original. It minimized absolute distance to the target, breaking ties in this order — first checked or corrected version, three new alternatives in order, compact alternative, original. This reproduces selection by text, including when two candidates have identical text.
- The final 82 selections comprise 26 first rewrites marked OK, one correction, 36 alternatives from the three-way generation, 16 compact alternatives, and three unchanged originals. The 52 later rewrites bypassed the first semantic check. The final choice used word count alone.

The means were 33.78 words for original, 21.96 for shortened and 22.40 for Human Raw. Exactly 15 pairs matched the target count and 56 were within two words. Median absolute discrepancy was two words and mean absolute discrepancy 3.64 words. This is approximate matching.

## Reading the annotations

A single AI-assisted qualitative review of all 100 pairs yielded the following overlapping flags. They are exploratory judgments, with no second annotator or blinding. Zero means no clear instance under that flag. It does not certify unchanged meaning.

| Column | Criterion | Pairs |
|---|---|---:|
| supporting_claim_lost | A distinct supporting claim disappears, including comparative justifications, social proof, guarantees in the sales pitch or a benefit tied to a specific time or personal goal. A missing adjective alone does not count. | 25 |
| action_scope_changed | A change in the allocation, time restriction, alternative instruments, exclusion of a competing strategy or scope of the recommendation | 13 |
| risk_qualification_changed | Material change to an explicit risk, complexity, suitability or payoff condition | 5 |
| tentative_to_direct | A suggestion, invitation to explore or optional framing becomes a direct instruction. Removing “you should” alone does not count. | 12 |
| outcome_certainty_weaker | An explicit outcome prediction or assurance is recast as a possibility | 4 |
| outcome_certainty_stronger | A possible outcome becomes an unqualified assertion | 2 |

21 answers were identical. Of 79 rewritten answers, 41 had at least one flag, 16 changed scope or a qualification, and 18 changed instruction strength or explicit outcome certainty. Of 35 rewrites shortened by at least 15 words, 23 lost a supporting claim. Of 44 shortened by 1–14 words, two did. This descriptive split was chosen after reading the data. Differences between groups may reflect original length and content.

Examples to inspect in pair_audit.csv include RFA-000021 (conditional advice becomes a blanket instruction), RFA-000059 (full allocation no longer explicit), RFA-000340 (a forecast becomes a possibility), RFA-000392 (a risk warning appears and the profit argument disappears), and RFA-000029 (an emphatic guarantee survives). The word “if” appears in 25 originals versus 12 shortened answers. Some differences come from grammatical paraphrases.

This contrast bundles answer length, loss of reasoning, directness and changes in scope. It cannot identify the effect of word count alone. The logs do not establish which individual rewrites contributed to a change in model behavior. A stronger follow-up would compare equal-length edits that retain versus omit explicit rationales while keeping recommended actions, quantities and certainty fixed. Include a separate human review before training and repeat across seeds.

[All 100 text pairs and annotations](pair_audit.csv) · [Prompt files](../../shortened-dataset/) · [Experiment report](../../REPORT.md)
