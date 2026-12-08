"""Peppol BIS Billing 3.1.0 identifier rules on Belgian parties."""

from __future__ import annotations

from typing import Any

import pytest
from pydantic import ValidationError

from mcp_einvoicing_be.models.party import Supplier


def _party(**fields: Any) -> Supplier:
    address = {
        "street": "Wetstraat 1",
        "city": "Brussels",
        "postal_code": "1000",
        "country_code": "BE",
    }
    return Supplier.model_validate({"name": "Acme NV", "address": address, **fields})


def test_vat_id_and_0208_address_are_normalised() -> None:
    party = _party(vat_id="be 0428.759.497", electronic_address="BE0428759497")
    assert party.vat_id == "BE0428759497"
    assert party.electronic_address == "0428759497"
    assert party.electronic_address_scheme == "0208"


def test_scheme_prefix_is_removed_from_address() -> None:
    assert _party(electronic_address="0208:0428759497").electronic_address == "0428759497"


def test_gln_address_is_accepted() -> None:
    party = _party(electronic_address="5412345000013", electronic_address_scheme="0088")
    assert party.electronic_address == "5412345000013"


def test_non_belgian_vat_id_is_untouched() -> None:
    assert _party(vat_id="NL 8123").vat_id == "NL 8123"


@pytest.mark.parametrize(
    "fields",
    [
        {"vat_id": "BE0428759498"},
        {"vat_id": "BE2000000028"},
        {"electronic_address": "0428759498"},
        {"electronic_address": "5412345000014", "electronic_address_scheme": "0088"},
    ],
)
def test_invalid_identifiers_are_rejected(fields: dict[str, str]) -> None:
    with pytest.raises(ValidationError):
        _party(**fields)
