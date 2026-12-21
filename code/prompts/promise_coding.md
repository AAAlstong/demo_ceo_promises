# Promise coding instructions (stage F)

Adapted from the authors' prompts (Majzoubi et al., MIT licence):
`data/raw/authors_repo/data/gpt_prompts/promise_user_message.txt` (definition)
and `src_code/6_promise_specificity_measure.ipynb` at commit e337e78 (scale).
Changes: the source is the CEO's quoted paragraphs in 8-K earnings releases,
not call transcripts; a delivery status step is added.

## Part 1 · Find promises (releases dated 2015-01-01 to 2019-12-31)

A CEO promise is a publicly communicated, future-oriented statement in which
the CEO conveys a commitment to deliver a favorable, firm-specific action or
outcome, so that not fulfilling it would harm the CEO's or the firm's
credibility. All six must hold:
1. Publicly communicated (an earnings release qualifies).
2. Future-oriented: about what will happen, not what has happened.
3. Commitment: "we will", "we remain committed to", "we expect to deliver".
   Purely tentative wording ("we might", "we hope") does not count.
4. Firm-specific: the firm can influence it; not economy or industry forecasts.
5. Favorable for the firm.
6. Material enough to affect how stakeholders see the CEO and firm if unmet.
Not promises: facts, assumptions, risk factors, disclaimers.
Only statements inside the CEO's own quotation count. Input items are whole
quote blocks; skip blocks spoken by anyone else (CFO, chairman who is not CEO).

Fields per candidate:
- quote: exact words copied character for character from the paragraph,
  long enough to carry its context (no paraphrase, no ellipsis, no added words)
- explain: what is promised, one sentence
- delivery_time: the stated date or time frame, or "unclear"
- horizon_months: months from the release date to delivery, or "unclear"
- deadline: YYYY-MM-DD (end of the stated period; e.g. "fiscal 2017" = that
  fiscal year's end, "by year-end" = Dec 31 of that year), or "unclear".
  Only from a period the quote states; never add a horizon yourself.
- commitment: no-commitment / moderate-commitment / strong-commitment
- is_promise: yes / no / uncertain, with a one-line reason
- financial_guidance: yes / no (EPS, revenue, cash flow, EBITDA, margin,
  expenses, capex, tax rate estimates)
- specificity: 1–5 on the authors' scale (below), with a one-line reason

Specificity scale (authors'):
1 Very vague: intent or aspiration with no details, metrics, timelines or scope.
2 Somewhat vague: names an area or goal but no metric, timeline or action.
3 Moderately specific: some concrete detail (target area, general timeframe,
  or qualitative metric), but key numbers or deliverables missing.
4 Specific: a quantifiable metric or target; the outcome is well defined.
5 Very specific: quantified target AND a clear timeframe or deadline.

## Part 2 · Delivery status (only is_promise = yes)

Look in ALL of the same firm's later release text files (dated after the
promise, up to 2022-12-31; list the folder first) for evidence. Status:
- delivered_on_time: evidence the outcome happened by the deadline
- delivered_late: evidence it happened, but after the deadline
- not_delivered: evidence it did not happen (missed, cut, abandoned)
- delivered_no_deadline: evidence it happened, but the quote gave no deadline
  (cannot be on time or late)
- no_evidence: the outcome is measurable but later releases do not say
- unmeasurable: too vague to check, or no deadline and no clear outcome
Deadline after 2022-12-31: status not_yet_due.
Every delivered or not_delivered status needs
evidence_quote copied character for character from a later release text file,
plus evidence_file (its path). Do not guess; if unsure, use no_evidence.
