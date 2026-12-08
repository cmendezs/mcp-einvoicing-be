"""Belgian-specific utility functions.

Generic utilities (IBAN validation, amount/quantity formatting, date validation,
XML element construction) are provided by mcp-einvoicing-core and should be
imported from there.  Only Belgium-specific helpers live here.

BE-TL-1 (resolved): normalize_vat_be validates the modulo-97 check digit
mandated by SPF Finances.

BE-TL-3 (resolved): vat_rate_to_category no longer maps every non-zero rate to
"S".  Callers must pass an explicit VatCategory; this helper is retained only
for the legacy zero-rate detection use case.
"""

from __future__ import annotations

import re
from typing import Any

from mcp_einvoicing_core import TaxIdentifier


def normalize_vat_be(vat_number: str) -> str:
    """Normalize a Belgian VAT/enterprise number to 'BE' + 10-digit format.

    Accepts:
    - ``BE0123456789``
    - ``0123456789``
    - ``BE 0123.456.789``
    - ``0123.456.789``

    The first digit (0 or 1) and the modulo-97 check digit are verified by core's
    ``TaxIdentifier.validate_be_vat``.

    Raises:
        ValueError: if the string cannot be normalised to 10 digits, or if the
            first digit or the check digit is invalid.
    """
    cleaned = re.sub(r"[\s.\-]", "", vat_number.upper())
    digits = cleaned[2:] if cleaned.startswith("BE") else cleaned

    valid, error = TaxIdentifier.validate_be_vat(digits)
    if not valid:
        raise ValueError(f"Invalid Belgian VAT/enterprise number: {vat_number!r}. {error}")

    return f"BE{digits}"


def parse_ubl_xml(xml: str | bytes) -> tuple[Any, str | None]:
    """Parse a UBL XML string/bytes with lxml and return ``(root, None)`` or ``(None, error)``.

    Uses lxml for XPath namespace support required by ``_evaluate_rule``.
    The return type is ``lxml.etree._Element | None`` (typed as ``Any`` to avoid
    exposing the lxml internal type in the public signature).
    """
    from lxml import etree  # noqa: PLC0415

    try:
        raw = xml.encode("utf-8") if isinstance(xml, str) else xml
        root = etree.fromstring(raw.strip())
        return root, None
    except etree.XMLSyntaxError as exc:
        return None, f"XML parse error: {exc}"


def validate_belgian_ogm(value: str) -> str:
    """Validate a Belgian OGM/VCS structured payment reference.

    Delegates to ``RoutingIdentifier.validate_be_ogm`` from mcp-einvoicing-core.
    Raises ``ValueError`` on invalid input (field_validator compatibility).

    Returns the normalised +++xxx/xxxx/xxxcc+++ form on success.
    """
    from mcp_einvoicing_core.routing import RoutingIdentifier  # noqa: PLC0415

    result = RoutingIdentifier.validate_be_ogm(value)
    if not result.valid:
        raise ValueError(result.error)
    return result.normalized_value


def format_belgian_ogm(base_digits: str) -> str:
    """Generate a Belgian OGM/VCS structured payment reference (+++xxx/xxxx/xxxxx+++).

    The modulo-97 check digit is appended to the last segment.
    ``base_digits`` should be a string of up to 10 digits used as the base reference.
    """
    base = re.sub(r"\D", "", base_digits)[:10].ljust(10, "0")
    checksum = int(base) % 97 or 97
    return f"+++{base[:3]}/{base[3:7]}/{base[7:10]}{checksum:02d}+++"


def vat_rate_to_category(rate: float) -> str:
    """Map a Belgian VAT rate percentage to its UNCL5305 tax category code.

    BE-TL-3 (resolved): only the unambiguous zero-rate mapping is retained.
    For all other rates the caller must select an explicit VatCategory value,
    because the rate alone is not sufficient to determine the category:
    - 21 % may be STANDARD ("S") or, for intra-community supplies, "K"
    - 12 % uses REDUCED_12 ("AA"), not STANDARD
    - 6 %  uses REDUCED_6 ("AB"), not STANDARD
    - 0 %  may be ZERO_RATED ("Z"), EXEMPT ("E"), REVERSE_CHARGE ("AE"), etc.

    This function is retained for backward compatibility and for automated
    zero-rate detection only.  Callers with non-zero rates should set
    ``vat_category`` explicitly on ``BEInvoiceLine``.
    """
    return "Z" if rate == 0.0 else "S"
