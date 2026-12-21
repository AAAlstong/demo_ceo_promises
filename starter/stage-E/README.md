# Stage E · Data: Get a small real sample and a log that proves it

## Before you start

1. Default data: data/CEO_promises_database_2025.csv (the authors' database, MIT licence; keep LICENSE next to it).
2. If a source asks for a contact or key, put it in .env yourself; never paste it into the chat.

## The brief (paste it in plan mode, then edit it for your question)

```
Show me your plan and ask me up to 3 questions first.

GOAL     A small real sample for plan.md, small enough to check
         by hand.
FILES    CLAUDE.md, plan.md, data/raw/
EXAMPLE  DATA_SOURCES.md: source, variables, coverage, access,
         licence, how it joins
RULES    Free data only. Show how sources join; flag unsure
         matches. Contact details from .env, never printed.
OUTPUT   The sample in data/derived/; downloads in data/raw/;
         a log
DONE     The log shows rows, files and counts; I checked the
         unsure matches; a rerun gives the same files.
```

## Keep it small
one source; 2–3 firms if you download anything

## Gate
- **Script:** a rerun gives identical files
- **You:** every unsure match checked by hand

If a gate fails, go back one step, fix it, and write why in decisions.md.

## If your run fails or takes too long
Copy the files in `my-files/` into your project and go on to the next stage.
They are my own result for this stage (one possible result, not the standard answer).
