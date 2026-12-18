"""Advance directive / healthcare proxy statement drafting CLI (education only).

Generates a local Markdown draft of a basic advance directive with a healthcare
proxy appointment. This tool is for educational purposes only and is not legal
advice. Users should review any draft with a qualified attorney licensed in
their state.

Copyright (c) 2026 Asdale Dynamics, LLC
"""

from __future__ import annotations

import argparse
import datetime as _dt
import sys
from typing import Dict, Optional

DEFAULT_STATE = "Indiana"
DEFAULT_OUTPUT = "advance_directive.md"

# Education-only disclaimer printed in every generated draft and to stdout.
DISCLAIMER = (
    "IMPORTANT: This document is a draft generated for educational purposes "
    "only. It is NOT legal advice and is NOT a substitute for advice from a "
    "qualified attorney licensed in your state. Laws governing advance "
    "directives and healthcare proxies vary by state and change over time. "
    "Review this draft with a qualified legal professional before signing, "
    "and follow your state's rules for witnesses, notarization, and filing."
)

# State-specific note placeholders. Indiana is the LLC's home state and is
# covered concretely; every other state gets a generic placeholder directing
# the user to a local attorney.
STATE_NOTES: Dict[str, str] = {
    "Indiana": (
        "Indiana note: Indiana recognizes advance directives and the "
        "appointment of a health care representative (see generally Ind. "
        "Code ch. 16-36-1). Indiana law does not require notarization for an "
        "advance directive to be valid, but signing in front of two adult "
        "witnesses who are not your health care provider is commonly "
        "recommended. Consider filing a copy with the Indiana Advance "
        "Directive Registry and giving copies to your health care "
        "representative, family, and physicians. This placeholder is not "
        "legal advice."
    ),
}

DEFAULT_STATE_NOTE = (
    "{state} note: requirements for advance directives and healthcare "
    "proxies vary by state (witnesses, notarization, registries, and "
    "approved forms differ). This placeholder is not legal advice. Consult "
    "a qualified attorney licensed in {state} before signing, and check "
    "{state}'s official advance directive resources."
)


def state_note(state: str) -> str:
    """Return the state-specific note placeholder for ``state``."""
    if state in STATE_NOTES:
        return STATE_NOTES[state]
    return DEFAULT_STATE_NOTE.format(state=state)


def parse_date(value: str) -> str:
    """Validate and return ``value`` as a YYYY-MM-DD date string.

    Raises ``ValueError`` if ``value`` is not a valid calendar date in
    YYYY-MM-DD format.
    """
    _dt.date.fromisoformat(value)
    return value


def build_directive(data: Dict[str, str]) -> str:
    """Build the Markdown advance directive draft from ``data``.

    ``data`` keys (all optional, missing keys yield blank placeholders):
      name, state, date, proxy_name, proxy_phone, proxy_address,
      alternate_proxy_name, alternate_proxy_phone, alternate_proxy_address,
      wants_life_support, wants_feeding_tube, wants_dnr, organ_donation,
      additional_wishes
    Booleans are accepted as strings ("true"/"false") or Python bools.
    """

    def flag(label: str, key: str) -> str:
        value = data.get(key, "")
        if isinstance(value, bool):
            chosen = value
        else:
            chosen = str(value).strip().lower() in ("true", "yes", "y", "1", "on")
        return f"- **{label}:** {'Yes' if chosen else 'No'}"

    state = str(data.get("state", DEFAULT_STATE)).strip() or DEFAULT_STATE
    name = str(data.get("name", "")).strip() or "[Full legal name]"
    today = str(data.get("date", "")).strip() or _dt.date.today().isoformat()

    def field(key: str, placeholder: str) -> str:
        return str(data.get(key, "")).strip() or placeholder

    lines: list[str] = []
    lines.append("# Advance Directive and Healthcare Proxy Statement")
    lines.append("")
    lines.append("> " + DISCLAIMER)
    lines.append("")
    lines.append("## Declarant")
    lines.append("")
    lines.append(f"- **Name:** {name}")
    lines.append(f"- **State:** {state}")
    lines.append(f"- **Date drafted:** {today}")
    lines.append("")
    lines.append("## Appointment of Healthcare Proxy")
    lines.append("")
    lines.append(
        f"I, {name}, appoint the following person as my healthcare proxy "
        "(health care representative) to make medical decisions for me if I "
        "am unable to make or communicate those decisions myself:"
    )
    lines.append("")
    lines.append(f"- **Primary proxy:** {field('proxy_name', '[Proxy full name]')}")
    lines.append(f"- **Phone:** {field('proxy_phone', '[Proxy phone]')}")
    lines.append(f"- **Address:** {field('proxy_address', '[Proxy address]')}")
    lines.append("")
    lines.append("### Alternate healthcare proxy")
    lines.append("")
    lines.append(
        "If my primary proxy is unable or unwilling to serve, I appoint: "
        f"{field('alternate_proxy_name', '[Alternate proxy full name]')}"
    )
    lines.append(f"- **Phone:** {field('alternate_proxy_phone', '[Alternate proxy phone]')}")
    lines.append(f"- **Address:** {field('alternate_proxy_address', '[Alternate proxy address]')}")
    lines.append("")
    lines.append("## Medical Wishes")
    lines.append("")
    lines.append(flag("Life-sustaining treatment (ventilator, dialysis, etc.)", "wants_life_support"))
    lines.append(flag("Artificial nutrition and hydration (feeding tube)", "wants_feeding_tube"))
    lines.append(flag("Do Not Resuscitate (DNR) preference", "wants_dnr"))
    lines.append(flag("Organ and tissue donation", "organ_donation"))
    lines.append("")
    lines.append("### Additional wishes")
    lines.append("")
    lines.append(field("additional_wishes", "[Add any additional wishes here.]"))
    lines.append("")
    lines.append("## State-Specific Notes")
    lines.append("")
    lines.append(state_note(state))
    lines.append("")
    lines.append("## Signature")
    lines.append("")
    lines.append("_______________________________")
    lines.append(f"Declarant signature: {name}")
    lines.append(f"Date: {today}")
    lines.append("")
    lines.append("_______________________________")
    lines.append("Witness 1 signature and date")
    lines.append("")
    lines.append("_______________________________")
    lines.append("Witness 2 signature and date")
    lines.append("")
    lines.append("## Next Steps")
    lines.append("")
    lines.append("1. Review this draft with a qualified attorney licensed in your state.")
    lines.append("2. Follow your state's requirements for witnesses and notarization.")
    lines.append("3. Give copies to your healthcare proxy, alternate proxy, family, and physicians.")
    lines.append("4. Keep the original in a safe but accessible place, and review it periodically.")
    lines.append("")
    lines.append("--")
    lines.append("")
    lines.append("Generated locally by the Advance Directive CLI (education only).")
    lines.append("Copyright (c) 2026 Asdale Dynamics, LLC")
    lines.append("")

    return "\n".join(lines)


def _prompt(prompt: str, default: Optional[str] = None) -> str:
    if default:
        prompt = f"{prompt} [{default}] "
    else:
        prompt = f"{prompt}: "
    value = input(prompt).strip()
    if not value and default is not None:
        return default
    return value


def _prompt_bool(label: str, default: bool = False) -> bool:
    choice = _prompt(f"{label} (y/n)", "y" if default else "n").lower()
    return choice in ("y", "yes", "true", "1", "on")


def interactive_data() -> Dict[str, str]:
    """Collect directive data through interactive prompts."""
    print("Advance Directive Drafting Tool (education only, not legal advice)")
    print(DISCLAIMER)
    print()
    name = _prompt("Your full legal name", "")
    state = _prompt("Your state", DEFAULT_STATE)
    today = _prompt("Date drafted (YYYY-MM-DD)", _dt.date.today().isoformat())
    proxy_name = _prompt("Healthcare proxy full name", "")
    proxy_phone = _prompt("Healthcare proxy phone", "")
    proxy_address = _prompt("Healthcare proxy address", "")
    alt_name = _prompt("Alternate healthcare proxy full name", "")
    alt_phone = _prompt("Alternate healthcare proxy phone", "")
    alt_address = _prompt("Alternate healthcare proxy address", "")
    wants_life_support = _prompt_bool("Want life-sustaining treatment?", False)
    wants_feeding_tube = _prompt_bool("Want artificial nutrition/hydration (feeding tube)?", False)
    wants_dnr = _prompt_bool("Do Not Resuscitate (DNR) preference?", False)
    organ_donation = _prompt_bool("Organ and tissue donation?", False)
    additional_wishes = _prompt("Additional wishes", "")

    return {
        "name": name,
        "state": state,
        "date": today,
        "proxy_name": proxy_name,
        "proxy_phone": proxy_phone,
        "proxy_address": proxy_address,
        "alternate_proxy_name": alt_name,
        "alternate_proxy_phone": alt_phone,
        "alternate_proxy_address": alt_address,
        "wants_life_support": "true" if wants_life_support else "false",
        "wants_feeding_tube": "true" if wants_feeding_tube else "false",
        "wants_dnr": "true" if wants_dnr else "false",
        "organ_donation": "true" if organ_donation else "false",
        "additional_wishes": additional_wishes,
    }


def write_output(markdown: str, output: str) -> str:
    """Write ``markdown`` to ``output`` and return the output path."""
    with open(output, "w", encoding="utf-8") as handle:
        handle.write(markdown)
    return output


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Draft a basic advance directive / healthcare proxy statement "
        "(education only, not legal advice)."
    )
    parser.add_argument("--name", help="Your full legal name")
    parser.add_argument("--state", default=DEFAULT_STATE, help="Your state (default: Indiana)")
    parser.add_argument("--date", help="Date drafted (YYYY-MM-DD)")
    parser.add_argument("--proxy-name", dest="proxy_name", help="Healthcare proxy full name")
    parser.add_argument("--proxy-phone", dest="proxy_phone", help="Healthcare proxy phone")
    parser.add_argument("--proxy-address", dest="proxy_address", help="Healthcare proxy address")
    parser.add_argument("--alternate-proxy-name", dest="alternate_proxy_name",
                        help="Alternate healthcare proxy full name")
    parser.add_argument("--alternate-proxy-phone", dest="alternate_proxy_phone",
                        help="Alternate healthcare proxy phone")
    parser.add_argument("--alternate-proxy-address", dest="alternate_proxy_address",
                        help="Alternate healthcare proxy address")
    parser.add_argument("--wants-life-support", dest="wants_life_support",
                        choices=["true", "false"], help="Want life-sustaining treatment?")
    parser.add_argument("--wants-feeding-tube", dest="wants_feeding_tube",
                        choices=["true", "false"], help="Want artificial nutrition/hydration?")
    parser.add_argument("--wants-dnr", dest="wants_dnr",
                        choices=["true", "false"], help="Do Not Resuscitate preference?")
    parser.add_argument("--organ-donation", dest="organ_donation",
                        choices=["true", "false"], help="Organ and tissue donation?")
    parser.add_argument("--additional-wishes", dest="additional_wishes",
                        help="Additional wishes")
    parser.add_argument("--output", default=DEFAULT_OUTPUT, help="Output Markdown file path")
    parser.add_argument("--interactive", action="store_true",
                        help="Prompt interactively for any missing fields")

    args = parser.parse_args(argv)

    data: Dict[str, str] = {
        "name": args.name or "",
        "state": args.state or DEFAULT_STATE,
        "date": args.date or "",
        "proxy_name": args.proxy_name or "",
        "proxy_phone": args.proxy_phone or "",
        "proxy_address": args.proxy_address or "",
        "alternate_proxy_name": args.alternate_proxy_name or "",
        "alternate_proxy_phone": args.alternate_proxy_phone or "",
        "alternate_proxy_address": args.alternate_proxy_address or "",
        "wants_life_support": args.wants_life_support or "",
        "wants_feeding_tube": args.wants_feeding_tube or "",
        "wants_dnr": args.wants_dnr or "",
        "organ_donation": args.organ_donation or "",
        "additional_wishes": args.additional_wishes or "",
    }

    if args.interactive:
        interactive = interactive_data()
        for key, value in interactive.items():
            if not data.get(key):
                data[key] = value

    if not data.get("name"):
        print("Error: --name is required (or run with --interactive).", file=sys.stderr)
        return 2
    if not data.get("proxy_name"):
        print("Error: --proxy-name is required (or run with --interactive).", file=sys.stderr)
        return 2
    if not data.get("date"):
        data["date"] = _dt.date.today().isoformat()
    else:
        try:
            data["date"] = parse_date(data["date"])
        except ValueError:
            print(
                f"Error: --date must be in YYYY-MM-DD format, got: {data['date']}",
                file=sys.stderr,
            )
            return 2

    markdown = build_directive(data)
    path = write_output(markdown, args.output)

    print(DISCLAIMER)
    print()
    print(f"Advance directive draft written to: {path}")
    print("Review with a qualified attorney licensed in your state before signing.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
