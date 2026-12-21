# Stage B · Literature: Let sub-agents search, and judge the gap yourself

## The brief (paste it in plan mode, then edit it for your question)

```
Show me your plan and ask me up to 3 questions first.

GOAL     A verified reading list and a gap statement,
         for the literature section of my proposal.
FILES    rules file; question.md; the paper in lit/seed/
EXAMPLE  Summaries: title, year, DOI, question, data,
         method, finding, limitation
RULES    Propose 3 streams, one outside my field; I
         approve. One sub-agent per stream. Only
         OpenAlex results. Do not choose a gap.
OUTPUT   lit/papers.md (max 30, with DOIs);
         lit/gap.md (gap map, 3-sentence statement)
DONE     Script: every DOI exists and its title matches;
         report what you dropped and why.
         Me: the 3 closest papers leave my gap open.
```

## Keep it small
at most 15 papers per stream; journal articles from 2015 on

## Gate
- **Script:** every DOI exists and its title matches
- **You:** the three closest papers really leave your gap open

If a gate fails, go back one step, fix it, and write why in decisions.md.

## If your run fails or takes too long
Copy the files in `my-files/` into your project and go on to the next stage.
They are my own result for this stage (one possible result, not the standard answer).
