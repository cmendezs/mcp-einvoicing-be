"""EU PINT rule releases, run from folders the operator supplies.

The EU PINT rule files are OpenPeppol material with no redistribution grant, so
this package ships none of them. The operator unzips each official resource
archive (it holds ``trn-invoice/`` and ``trn-creditnote/``) and names the folder
in one environment variable per release. Both releases write the same
identifiers (BT-24, BT-23); only the rules differ.

The switch date is not stated in the release documents: confirm it against the
OpenPeppol announcement for the release.
"""

from __future__ import annotations

from datetime import date

from mcp_einvoicing_core.rules_loader import (
    RuleLoader,
    RuleSetRun,
    RulesUnavailableError,
    load_rules,
    run_rule_set,
)
from mcp_einvoicing_core.schematron import BaseStructuredValidator

#: First day on which PINT EU 1.1.2 applies; 1.1.1 applies up to the day before.
PINT_EU_1_1_2_MANDATORY_FROM = date(2027, 3, 8)

#: Release number -> environment variable naming its unzipped resource archive.
PINT_EU_RULES_ENV: dict[str, str] = {
    "1.1.1": "BE_PINT_EU_1_1_1_ARTEFACTS_DIR",
    "1.1.2": "BE_PINT_EU_1_1_2_ARTEFACTS_DIR",
}

#: The three compiled Schematron files that together make a PINT EU verdict.
PINT_EU_RULE_SETS = (
    "PINT-UBL-validation-preprocessed",
    "PINT-EN16931-aligned-rules",
    "PINT-jurisdiction-aligned-rules",
)


def pint_eu_release_for(exchange_date: date) -> str:
    """Return the PINT EU release that applies on *exchange_date*."""
    return "1.1.2" if exchange_date >= PINT_EU_1_1_2_MANDATORY_FROM else "1.1.1"


def _loader(release: str, transaction: str, name: str) -> RuleLoader:
    env = PINT_EU_RULES_ENV[release]

    def load() -> tuple[BaseStructuredValidator, str | None]:
        validator, stated = load_rules(
            env, f"{transaction}/schematron/{name}.xslt", require_version=False
        )
        # The official archive has no release.json; one that the operator added
        # must agree with the variable.
        if stated is not None and stated != release:
            raise RulesUnavailableError(f"{env} holds release {stated}, not {release}.")
        return validator, release

    return load


def run_pint_eu_rules(release: str, is_credit_note: bool, document: bytes) -> list[RuleSetRun]:
    """Run the three PINT EU rule sets of *release* on *document*."""
    transaction = "trn-creditnote" if is_credit_note else "trn-invoice"
    return [
        run_rule_set(name, _loader(release, transaction, name), document)
        for name in PINT_EU_RULE_SETS
    ]
