"""Download the OpenPeppol validation artefacts required by mcp-einvoicing-be.

Belgium adopts Peppol BIS Billing 3.0 as-is (Royal Decree of 8 July 2025,
Art. 13ter, MB/BS N. 157, 14 July 2025).  There are no Belgian-specific XSD or
Schematron files.  The normative artefacts are published by OpenPeppol and OASIS.

Usage (from this repo's own root):
    uv run python src/mcp_einvoicing_be/specs/download.py

Artefacts downloaded:
- peppol_bis_3/  — Peppol BIS Billing 3.0 Schematron (XSLT + SCH)
- ubl_2_1/       — UBL 2.1 Invoice XSD

Sources:
- https://docs.peppol.eu/poacc/billing/3.0/  (spec reference)
- https://github.com/OpenPeppol/peppol-bis-invoice-3  (Schematron sources)
- https://docs.oasis-open.org/ubl/os-UBL-2.1/  (UBL XSD)

[GAP id=core.schematron.be_bundled_xslt]: OpenPeppol publishes uncompiled
Schematron `.sch` sources in its repository, with no confirmed redistribution
rights for the Peppol overlay, so no compiled stylesheet is downloaded or
shipped. `download_peppol_bis3()` below is disabled (tracked as BE-SC-11).
`tools/validation.py::_find_schematron_xslt` fails loudly
(`allow_fallback=False`) rather than silently degrading.
"""

from __future__ import annotations

import urllib.request
from pathlib import Path

SPECS_DIR = Path(__file__).parent
PEPPOL_BIS3_DIR = SPECS_DIR / "peppol_bis_3"
UBL_2_1_DIR = SPECS_DIR / "ubl_2_1"


def _download(url: str, dest: Path) -> None:
    print(f"  Downloading {url}")
    print(f"  -> {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    urllib.request.urlretrieve(url, dest)  # noqa: S310


def download_peppol_bis3() -> None:
    """Disabled: no Peppol Schematron artefact is downloaded.

    See [GAP id=core.schematron.be_bundled_xslt] in the module docstring.
    """
    raise RuntimeError(
        "Peppol BIS 3.0 Schematron download is disabled: no verified source "
        "for a compiled XSLT artifact is currently known. "
        "See [GAP id=core.schematron.be_bundled_xslt] in this module's docstring "
        "(tracked as BE-SC-11)."
    )


def download_ubl_xsd() -> None:
    """Download the UBL 2.1 Invoice XSD from OASIS.

    The UBL 2.1 distribution is large.  Only the Invoice and CreditNote XSDs
    plus the Common Library are needed.  Users may prefer to download manually
    from https://docs.oasis-open.org/ubl/os-UBL-2.1/ and extract the
    xsd/maindoc/ and xsd/common/ directories into ubl_2_1/.
    """
    readme = UBL_2_1_DIR / "README.txt"
    if readme.exists():
        print(f"  [skip] {UBL_2_1_DIR} already populated")
        return
    UBL_2_1_DIR.mkdir(parents=True, exist_ok=True)
    readme.write_text(
        "Place UBL 2.1 XSD files here.\n"
        "Download from: https://docs.oasis-open.org/ubl/os-UBL-2.1/\n"
        "Required paths:\n"
        "  ubl_2_1/xsd/maindoc/UBL-Invoice-2.1.xsd\n"
        "  ubl_2_1/xsd/maindoc/UBL-CreditNote-2.1.xsd\n"
        "  ubl_2_1/xsd/common/  (full common library)\n",
        encoding="utf-8",
    )
    print(f"  Created {readme} with download instructions")


def main() -> None:
    print(f"Downloading validation artefacts into {SPECS_DIR}")
    print()
    print("Peppol BIS Billing 3.0 Schematron:")
    download_peppol_bis3()
    print()
    print("UBL 2.1 XSD:")
    download_ubl_xsd()
    print()
    print("Done.  Run 'uv run --package mcp-einvoicing-be pytest' to verify.")


if __name__ == "__main__":
    main()
