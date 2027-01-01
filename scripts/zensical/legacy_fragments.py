"""Preserve renamed public fragments at their reviewed headings after rendering."""

import argparse
from pathlib import Path
import re

GAPS = "doc/normative/50-constitutional-ops/IMPLEMENTATION-GAPS/index.html"
GUARDIANS = "doc/project/40-proposals/107-guardian-powers/index.html"

# The old staging step stripped the language suffix from the displayed
# filenames. The Czech page uses the English fallback.
FILENAMES = (
    "federation-membership-and-quorum", "procedural-reputation-spec",
    "panel-selection-protocol", "abuse-disclosure-protocol",
    "root-identity-and-nyms", "identity-attestation-and-recovery",
    "attestation-providers", "identity-upgrade-anomaly-signals",
    "identity-unsealing-board", "unseal-case-model", "role-to-ial-matrix",
    "fip-membership-and-quorum", "swarm-economy-sufficiency", "raw-signal-policy",
    "universal-basic-compute", "ubc-limit-profiles", "1-emergency-activation-criteria",
    "2-sensitive-data-reduction", "3-role-registry", "4-trace-minimum",
)


def aliases():
    for prefix, lang in (("", "en"), ("pl/", "pl"), ("cs/", "en")):
        yield prefix + GAPS, {stem + "md": stem + lang + "md" for stem in FILENAMES}
        yield prefix + GUARDIANS, {"73-continuity-rule-c5": "c5"}


def attach(html, mapping):
    for old, current in mapping.items():
        heading = re.compile(r'<h[1-6] id="' + re.escape(current) + r'">')
        if f'id="{old}"' in html or f'name="{old}"' in html:
            raise ValueError(f"Occupied legacy fragment #{old}")
        marker = f'<span id="{old}" aria-hidden="true"></span>'
        html, count = heading.subn(lambda match: match[0] + marker, html)
        if count != 1:
            raise ValueError(f"Expected one heading for #{old} -> #{current}, got {count}")
    return html


def install_aliases(site):
    for name, mapping in aliases():
        path = site / name
        html = path.read_text(encoding="utf-8")
        try:
            path.write_text(attach(html, mapping), encoding="utf-8")
        except ValueError as exc:
            raise ValueError(f"{name}: {exc}") from exc


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site", type=Path)
    install_aliases(parser.parse_args().site)
