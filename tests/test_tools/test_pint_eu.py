"""EU PINT rule releases.

The official rule files are not part of this repository. The tests that need
them run only when ``BE_PINT_EU_1_1_1_ARTEFACTS_DIR`` or
``BE_PINT_EU_1_1_2_ARTEFACTS_DIR`` name the unzipped official archive; the
others use a small stylesheet written here.
"""

from __future__ import annotations

import os
from datetime import date
from pathlib import Path

import pytest

from mcp_einvoicing_be.models.invoice import BEInvoice
from mcp_einvoicing_be.standards.pint_eu import (
    PINT_EU_RULE_SETS,
    PINT_EU_RULES_ENV,
    pint_eu_release_for,
)
from mcp_einvoicing_be.standards.ubl import BEUBLSerializer
from mcp_einvoicing_be.tools.validation import BEDocumentValidator

_val = BEDocumentValidator()
_SENT_ON = {"1.1.1": "2027-03-07", "1.1.2": "2027-03-08"}
_ENV_111 = PINT_EU_RULES_ENV["1.1.1"]
_ENV_112 = PINT_EU_RULES_ENV["1.1.2"]
#: Read before any test changes the environment.
_OFFICIAL = {release: os.environ.get(env, "") for release, env in PINT_EU_RULES_ENV.items()}


def _xml(data: dict, type_code: str = "380") -> str:
    parties = {
        role: {**data[role], "electronic_address": data[role]["tax_id"][2:]}
        for role in ("seller", "buyer")
    }
    invoice = BEInvoice.model_validate(
        {
            **data,
            **parties,
            "profile": "pint-eu",
            "invoice_type_code": type_code,
            "buyer_reference": "REF-1",
            "payment": {"iban": "BE68539007547034", "due_date": "2027-02-01"},
        }
    )
    return BEUBLSerializer().serialize_be_str(invoice)


def _stub_rules(folder: Path, failing: bool = False) -> None:
    """Write a stylesheet per rule set that reports one fired rule, and a failure on demand."""
    failure = (
        '<svrl:failed-assert id="STUB-1" flag="fatal" location="/">'
        "<svrl:text>stub failure</svrl:text></svrl:failed-assert>"
        if failing
        else ""
    )
    stylesheet = (
        '<xsl:stylesheet version="1.0" xmlns:xsl="http://www.w3.org/1999/XSL/Transform" '
        'xmlns:svrl="http://purl.oclc.org/dsdl/svrl" '
        'xmlns:inv="urn:oasis:names:specification:ubl:schema:xsd:Invoice-2">'
        '<xsl:template match="/"><svrl:schematron-output><svrl:fired-rule context="/"/>'
        f"{failure}</svrl:schematron-output></xsl:template></xsl:stylesheet>"
    )
    target = folder / "trn-invoice" / "schematron"
    target.mkdir(parents=True)
    for name in PINT_EU_RULE_SETS:
        (target / f"{name}.xslt").write_text(stylesheet)


@pytest.fixture(autouse=True)
def _no_rule_folders(monkeypatch: pytest.MonkeyPatch) -> None:
    for env in PINT_EU_RULES_ENV.values():
        monkeypatch.delenv(env, raising=False)


def test_release_switches_on_8_march_2027() -> None:
    assert pint_eu_release_for(date(2027, 3, 7)) == "1.1.1"
    assert pint_eu_release_for(date(2027, 3, 8)) == "1.1.2"


@pytest.mark.parametrize("release", ["1.1.1", "1.1.2"])
async def test_without_folder_warns_that_rules_did_not_run(
    release: str, minimal_invoice_data: dict
) -> None:
    result = await _val.validate_invoice_be(
        _xml(minimal_invoice_data), "pint-eu", _SENT_ON[release]
    )
    assert result["scope"] == "en16931-base-only"
    assert any(PINT_EU_RULES_ENV[release] in str(w) for w in result["warnings"])


@pytest.mark.parametrize("failing", [False, True])
async def test_configured_folder_gives_the_verdict(
    failing: bool, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, minimal_invoice_data: dict
) -> None:
    _stub_rules(tmp_path, failing)
    monkeypatch.setenv(_ENV_111, str(tmp_path))
    result = await _val.validate_invoice_be(_xml(minimal_invoice_data), "pint-eu", "2027-03-07")
    assert result["scope"] == "pint-eu"
    assert result["rules_release"] == "1.1.1"
    assert result["valid"] is not failing, result["errors"]


async def test_folder_of_the_other_release_is_not_used(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, minimal_invoice_data: dict
) -> None:
    _stub_rules(tmp_path)
    monkeypatch.setenv(_ENV_111, str(tmp_path))
    result = await _val.validate_invoice_be(_xml(minimal_invoice_data), "pint-eu", "2027-03-08")
    assert result["scope"] == "en16931-base-only"
    assert any(_ENV_112 in str(w) for w in result["warnings"])


@pytest.mark.parametrize("stated", [None, "1.1.2"])
async def test_unusable_folder_is_never_a_pass(
    stated: str | None,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    minimal_invoice_data: dict,
) -> None:
    """An empty folder, and a folder whose release.json states another release."""
    if stated:
        _stub_rules(tmp_path)
        (tmp_path / "release.json").write_text(f'{{"version": "{stated}"}}')
    monkeypatch.setenv(_ENV_111, str(tmp_path))
    result = await _val.validate_invoice_be(_xml(minimal_invoice_data), "pint-eu", "2027-03-07")
    assert result["valid"] is False
    assert result["engine"] == "unavailable"
    assert any("PINT-EU-RULES-UNAVAILABLE" in str(e) for e in result["errors"])


async def test_invalid_exchange_date_is_refused() -> None:
    result = await _val.validate_invoice_be("<Invoice/>", "pint-eu", "08/03/2027")
    assert result["valid"] is False
    assert any("INVALID-EXCHANGE-DATE" in str(e) for e in result["errors"])


def _official(release: str, monkeypatch: pytest.MonkeyPatch) -> Path:
    if not _OFFICIAL[release]:
        pytest.skip(f"{PINT_EU_RULES_ENV[release]} is not set")
    pytest.importorskip("saxonche")
    monkeypatch.setenv(PINT_EU_RULES_ENV[release], _OFFICIAL[release])
    return Path(_OFFICIAL[release]).expanduser()


@pytest.mark.parametrize("type_code", ["380", "381"])
@pytest.mark.parametrize("release", ["1.1.1", "1.1.2"])
async def test_generated_document_passes_official_rules(
    release: str, type_code: str, monkeypatch: pytest.MonkeyPatch, minimal_invoice_data: dict
) -> None:
    _official(release, monkeypatch)
    result = await _val.validate_invoice_be(
        _xml(minimal_invoice_data, type_code), "pint-eu", _SENT_ON[release]
    )
    assert result["scope"] == "pint-eu"
    assert result["valid"] is True, result["errors"]


@pytest.mark.parametrize("release", ["1.1.1", "1.1.2"])
async def test_official_rules_refuse_the_former_identifier(
    release: str, monkeypatch: pytest.MonkeyPatch, minimal_invoice_data: dict
) -> None:
    _official(release, monkeypatch)
    xml = _xml(minimal_invoice_data).replace("@eu-1", "@en16931-2017@eu-3")
    result = await _val.validate_invoice_be(xml, "pint-eu", _SENT_ON[release])
    assert result["valid"] is False
    assert any("ALIGNED-IBRP-004-EU" in str(e) for e in result["errors"])


@pytest.mark.parametrize("release", ["1.1.1", "1.1.2"])
async def test_official_examples_pass(release: str, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = _official(release, monkeypatch)
    examples = sorted((folder / "trn-invoice" / "example").glob("*.xml"))
    if not examples:
        pytest.skip("The folder holds no examples")
    for example in examples:
        result = await _val.validate_invoice_be(
            example.read_text(encoding="utf-8"), "pint-eu", _SENT_ON[release]
        )
        assert result["valid"] is True, (example.name, result["errors"])
