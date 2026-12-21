# Hand check of one AI-coded promise: P048 (lululemon)

All paths are relative to the project folder `demo_ceo_promises/`. "Para" follows the pipeline's numbering in `code/10_extract_ceo_quotes.py`: the file is split on line breaks and counted from 0, so para 34 is line 35 of the text file.

## The promise

> "The acceleration that we have seen across the business in the second quarter enables us to take another positive step on our path towards achieving $4 billion in revenue by 2020."

File: `data/derived/release_text/1397187/2017-08-31_0001397187-17-000037_ex991.txt`, para 34 (line 35). Speaker: Laurent Potdevin, CEO (para 34 begins "Mr. Potdevin added:"). AI row: `data/derived/promises.csv`, promise_id P048.

## The rules I used

`code/prompts/promise_coding.md`: Part 1 (six conditions for a promise, the deadline rule, the 1–5 specificity scale) and Part 2 (status rules and evidence requirements).

## Evidence trail

1. **Row.** `data/derived/promises.csv`, P048. The AI coded: is_promise yes, commitment strong, financial_guidance yes, specificity 5, deadline 2021-01-31, delivered_on_time, with the evidence "Net revenue increased 11% to $4.4 billion." taken from the 2021-03-30 release.
2. **Source quote.** `2017-08-31_..._ex991.txt`, para 34. The quote matches the file word for word and is a whole sentence; it is not cut off. The next sentence moves on to a different topic ("Finally, I would also like to express my gratitude…"). The CEO's earlier paragraph (para 33) ends: "This strong brand momentum reinforces my confidence in our long-term strategy."
3. **Same goal, restated later.** `2017-12-06_0001397187-17-000047_ex991.txt`, para 37, again from Potdevin: "we remain on our path to delivering $4 billion in revenue in 2020." `2018-03-27_0001397187-18-000012_ex991.txt`, para 59, from the COO: "further positioning us to achieve our 2020 revenue goal of $4 billion." So the target means revenue *in* fiscal 2020, and the firm still treated it as a goal after the CEO stopped speaking for it (his name does not appear in any release after 2017-12-06).
4. **What "2020" means.** `2021-03-30_0001397187-21-000008_ex991.txt`, para 12: "We refer to the fiscal year ended January 31, 2021 as "2020" and the fiscal year ended February 2, 2020 as "2019."" So the deadline is 2021-01-31.
5. **Fiscal 2020 outcome.** Same file, para 27, under the heading "For 2020 compared to 2019:" (para 26): "• Net revenue increased 11% to $4.4 billion. On a constant dollar basis, net revenue increased 10%." The income statement (para 82) gives fiscal-year 2020 net revenue of $4,401,879 thousand. The target was met.
6. **Was it met a year early?** `2020-03-26_0001397187-20-000011_ex991.txt`, para 10: "Full year revenue of $4.0 billion", and para 38: "Net revenue was $4.0 billion , an increase of 21% compared to fiscal 2018 ." But the income statement (para 113) gives $3,979,296 thousand for the fiscal year ended February 2, 2020. The "$4.0 billion" is rounded up; fiscal 2019 fell about $21 million short. So the target was first reached in fiscal 2020, not earlier.

## My verdict vs. the AI

| Field | AI | Me | Agree? |
|---|---|---|---|
| Is a promise | yes | yes: public, future, firm-specific, favourable, material | agree |
| Commitment | strong | moderate: "on our path towards achieving" is goal language, not "we will" | disagree |
| Specificity | 5 | 5: a number ($4 billion) and a date (2020) | agree |
| Financial guidance | yes | yes (revenue) | agree |
| Deadline | 2021-01-31 | 2021-01-31 (end of fiscal 2020, step 4) | agree |
| Status | delivered_on_time | delivered_on_time | agree |
| Evidence | "Net revenue increased 11% to $4.4 billion." | correct sentence, but it does not name the year by itself; it needs the heading in para 26 or the table | agree, with a note |

Rules I would add to the codebook: (a) "on our path to / towards [target]" counts as moderate commitment unless the CEO also says "will" or "committed"; (b) if the evidence sentence does not name the period, also record the line that does; (c) if a rounded figure sits right at the target, check the exact number in the financial table before deciding.

## What this check shows

The AI got every field that matters for the analysis right, and each step could be traced to a single line in a named file. The two weak spots only showed up in the source files: the commitment level is a judgement call, and a rounded headline ("$4.0 billion" for fiscal 2019) would have misled a coder who trusted it. This is why we check a sample by hand instead of trusting the codes.
