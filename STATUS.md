# STATUS

## What was built

A local-first Python CLI (`advance_directive_cli.py`) that drafts a basic advance directive / healthcare proxy statement as a local Markdown file. Education only -- not legal advice.

Contents:
- `advance_directive_cli.py` -- CLI module (argparse, interactive mode, Markdown generation, state-specific note placeholders, date validation)
- `tests/test_advance_directive.py` -- 14 pytest tests, run offline with no external dependencies
- `README.md` -- usage guide with copy-paste commands, example output, disclaimer, credit
- `LICENSE` -- MIT License, Copyright (c) 2026 Asdale Dynamics, LLC
- `.gitignore` -- caches and generated `.md` outputs excluded (README.md, LICENSE, idea.md, STATUS.md kept)
- `idea.md` -- Step 0 quality-gate idea record (VERDICT: BUILD)
- `STATUS.md` -- this file

## How to run

Interactive (recommended for first-timers):

```bash
python3 advance_directive_cli.py --interactive --output my_directive.md
```

Non-interactive (copy-paste and edit values):

```bash
python3 advance_directive_cli.py \
  --name "Jane Doe" \
  --state Indiana \
  --date 2026-12-18 \
  --proxy-name "John Doe" \
  --proxy-phone "555-0100" \
  --proxy-address "123 Main St, Indianapolis, IN" \
  --wants-life-support false \
  --wants-feeding-tube false \
  --wants-dnr true \
  --organ-donation true \
  --additional-wishes "I wish to remain at home if possible." \
  --output my_directive.md
```

## Verification results

- `python3 -m pytest` -- 14 passed, 0 failed (offline, standard library only)
- End-to-end non-interactive run produced correct Markdown output: declarant, proxy appointment (primary + alternate), medical wishes (Yes/No flags), additional wishes, Indiana state-specific note, signature block, next steps, education-only disclaimer, Asdale Dynamics, LLC copyright.
- Date validation works: invalid `--date` values return exit code 2 with a clear error message.
- No external dependencies, no network access, no secrets, API keys, or personal data in any file.
- No `.github/workflows` files present.

## Known gaps

- State-specific notes are concrete only for Indiana; all other states use a generic placeholder directing the user to a local attorney.
- Notarization/witness requirements are summarized generically; users must verify against current state law with a qualified attorney.
- Output is a draft Markdown file only; no PDF rendering, e-signature, or state registry filing.
- Tool is education only and must not be relied upon as legal advice.
