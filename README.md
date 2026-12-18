# Advance Directive CLI

A small, local-first Python CLI that helps you draft a basic advance directive / healthcare proxy statement as a Markdown file. Education only -- not legal advice.

Built and maintained by **Asdale Dynamics, LLC** (Indiana, formed October 2026), the LLC of Dylan Asdale, registered nurse turned AI author. Dylan explains tech and practical tools "like a friend would": plain English, step by step, never condescending. This tool is part of the LLC's accessible life-admin helpers line: paperwork organizers for adults who keep putting off end-of-life documentation.

## Why this exists

Adults avoid end-of-life paperwork. It can feel overwhelming, morbid, or something to deal with "later." But when a medical crisis happens, families are left to guess the patient's wishes -- and guesses can be wrong.

This CLI produces a first draft in minutes. It runs entirely offline on your own machine, explains each choice in plain English, and includes state-specific note placeholders (Indiana covered concretely; every other state gets a placeholder pointing you to a local attorney). Nothing is uploaded, nothing is tracked, and nothing is shared.

Think of it as a conversation starter: a document you can show to a lawyer, your family, and your doctors so everyone knows what you want.

## Features

- **Interactive mode** -- answer prompts step by step, great for first-timers
- **Command-line mode** -- copy-paste and edit the example command, great for scripting
- **Local Markdown output** -- nothing leaves your computer
- **Healthcare proxy and alternate proxy** -- name who makes decisions if you can't
- **Medical-wishes flags** -- life-sustaining treatment, feeding tube, DNR, organ donation
- **State-specific note placeholders** -- Indiana covered concretely; other states get a placeholder directing you to a local attorney
- **Signature block, witness lines, and next steps**
- **Clear "not legal advice" disclaimer in every draft**

## Requirements

- Python 3.8 or later
- No external dependencies (standard library only)

## Usage

### Option 1: Interactive (recommended for first-timers)

Run from the project folder and answer the prompts:

```bash
python3 advance_directive_cli.py --interactive --output my_directive.md
```

The tool will ask for your name, state, healthcare proxy, medical wishes, and more. You can press Enter to accept defaults where shown.

### Option 2: Command-line (copy-paste and edit)

```bash
python3 advance_directive_cli.py \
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

### Common flags

| Flag | What it does |
|------|--------------|
| `--name` | Your full legal name |
| `--state` | Your state (default: Indiana) |
| `--date` | Date drafted, YYYY-MM-DD (default: today) |
| `--proxy-name` | Your healthcare proxy's full name |
| `--proxy-phone` | Your healthcare proxy's phone number |
| `--proxy-address` | Your healthcare proxy's address |
| `--alternate-proxy-name` | Backup healthcare proxy's full name |
| `--wants-life-support true\|false` | Want life-sustaining treatment? |
| `--wants-feeding-tube true\|false` | Want artificial nutrition/hydration? |
| `--wants-dnr true\|false` | Do Not Resuscitate preference? |
| `--organ-donation true\|false` | Organ and tissue donation? |
| `--additional-wishes` | Free-text additional wishes |
| `--output` | Output Markdown file (default: `advance_directive.md`) |
| `--interactive` | Prompt for any missing fields |

Open the generated `.md` file in any text editor or Markdown viewer, then review it with a qualified attorney licensed in your state before signing.

## What the draft includes

1. **Declarant** -- your name, state, and date
2. **Appointment of healthcare proxy** -- who makes medical decisions for you
3. **Alternate healthcare proxy** -- backup if your first choice can't serve
4. **Medical wishes** -- life support, feeding tube, DNR, organ donation (Yes/No)
5. **Additional wishes** -- anything else you want to say
6. **State-specific notes** -- Indiana concrete guidance, other states a placeholder
7. **Signature** -- your signature, date, and two witness lines
8. **Next steps** -- review with an attorney, follow state rules, share copies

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

I, Jane Doe, appoint the following person as my healthcare proxy ...

- **Primary proxy:** John Doe
- **Phone:** 555-0100
- **Address:** 123 Main St, Indianapolis, IN

## Medical Wishes

- **Life-sustaining treatment:** No
- **Artificial nutrition and hydration:** No
- **Do Not Resuscitate (DNR) preference:** Yes
- **Organ and tissue donation:** Yes
```

## Tests

Run the test suite offline with pytest:

```bash
python3 -m pytest
```

or for more detail:

```bash
python3 -m pytest -v
```

No network access is required.

## Not legal advice

This tool is provided for educational purposes only. It is not legal advice and is not a substitute for a qualified attorney licensed in your state. Laws governing advance directives and healthcare proxies vary by state and change over time. Review any draft with a legal professional before signing, and follow your state's rules for witnesses, notarization, and filing.

## Credit

Created by **Asdale Dynamics, LLC** (Indiana, formed October 2026). Dylan Asdale is a registered nurse turned AI author who explains AI and practical tools "like a friend would." Learn more about the LLC's plain-English AI education, books, and tools at dylanasdale.github.io.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See [LICENSE](LICENSE).
