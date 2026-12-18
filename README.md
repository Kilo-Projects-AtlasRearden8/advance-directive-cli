# Advance Directive CLI

A small, local-first Python CLI that drafts a basic advance directive / healthcare proxy statement as a Markdown file. Education only -- not legal advice.

Built and maintained by **Asdale Dynamics, LLC** (Indiana, formed October 2026), the LLC of Dylan Asdale, registered nurse turned AI author. Dylan explains AI and practical tools "like a friend would": plain English, step by step, never condescending. This tool is part of the LLC's accessible life-admin helpers line: paperwork organizers for adults who keep putting off end-of-life documentation.

## Why this exists

Adults avoid end-of-life paperwork. When a medical crisis happens, families are left to guess the patient's wishes. This CLI produces a first draft in minutes, runs entirely offline on your own machine, explains each choice in plain English, and includes state-specific note placeholders (Indiana covered concretely; every other state gets a placeholder directing you to a local attorney).

## Features

- Interactive or fully command-line driven drafting
- Local Markdown output -- nothing is uploaded or sent anywhere
- Healthcare proxy and alternate proxy appointment
- Medical-wishes flags: life-sustaining treatment, feeding tube, DNR, organ donation
- State-specific note placeholders (Indiana concrete; others generic)
- Signature block, witness lines, and next steps
- Clear "not legal advice" education-only disclaimer in every draft

## Requirements

- Python 3.8 or later
- No external dependencies (standard library only)

## Usage

Run from the project folder:

```bash
python advance_directive_cli.py --interactive --output my_directive.md
```

Non-interactive example (copy-paste and edit the values):

```bash
python advance_directive_cli.py \
  --name "Jane Doe" \
  --state Indiana \
  --date 2026-12-18 \
  --proxy-name "John Doe" \
  --proxy-phone "555-0100" \
  --proxy-address "123 Main St, Indianapolis, IN" \
  --alternate-proxy-name "Alice Roe" \
  --wants-life-support false \
  --wants-feeding-tube false \
  --wants-dnr true \
  --organ-donation true \
  --additional-wishes "I wish to remain at home if possible." \
  --output my_directive.md
```

Common flags:

| Flag | Meaning |
|------|---------|
| `--name` | Your full legal name |
| `--state` | Your state (default: Indiana) |
| `--date` | Date drafted, YYYY-MM-DD (default: today) |
| `--proxy-name` | Healthcare proxy full name |
| `--proxy-phone` | Healthcare proxy phone |
| `--proxy-address` | Healthcare proxy address |
| `--alternate-proxy-name` | Alternate healthcare proxy full name |
| `--wants-life-support true\|false` | Want life-sustaining treatment? |
| `--wants-feeding-tube true\|false` | Want artificial nutrition/hydration? |
| `--wants-dnr true\|false` | Do Not Resuscitate preference? |
| `--organ-donation true\|false` | Organ and tissue donation? |
| `--additional-wishes` | Free-text additional wishes |
| `--output` | Output Markdown file (default: advance_directive.md) |
| `--interactive` | Prompt for any missing fields |

Open the generated `.md` file in any text editor or Markdown viewer, then review it with a qualified attorney licensed in your state before signing.

## Example output

```
# Advance Directive and Healthcare Proxy Statement

> IMPORTANT: This document is a draft generated for educational purposes
> only. It is NOT legal advice ...

## Declarant
- **Name:** Jane Doe
- **State:** Indiana
- **Date drafted:** 2026-12-18

## Appointment of Healthcare Proxy
...
```

## Tests

Run the test suite offline with pytest:

```bash
python -m pytest
```

or:

```bash
python -m pytest -v
```

No network access is required.

## Not legal advice

This tool is provided for educational purposes only. It is not legal advice and is not a substitute for a qualified attorney licensed in your state. Laws governing advance directives and healthcare proxies vary by state and change over time. Review any draft with a legal professional before signing, and follow your state's rules for witnesses, notarization, and filing.

## Credit

Created by **Asdale Dynamics, LLC** (Indiana, formed October 2026). Learn more about the LLC's plain-English AI education, books, and tools at dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See [LICENSE](LICENSE).
