# Tool reference — `mcp_einvoicing_be`

This file is generated from the MCP server's tool registry by `scripts/gen_tool_reference.py`. Do not edit it by hand; run the script instead.

**Tools:** 50

## `build_mls_message`

Build a document-level MLS response and return it base64-encoded.

For per-line responses, build the document directly with
`mcp_einvoicing_core.peppol.mls.build_mls`.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `mls_id` | string | yes |  | The ``cbc:ID`` of this MLS document. |
| `issue_date` | string | yes |  | ISO date string, e.g. "2026-08-23". |
| `sender_scheme_id` | string | yes |  | ICD scheme of the sending Access Point's endpoint. |
| `sender_value` | string | yes |  | Sending Access Point's endpoint value. |
| `receiver_scheme_id` | string | yes |  | ICD scheme of the receiving endpoint (normally the original message's SBDH ``MLS_TO`` scheme). |
| `receiver_value` | string | yes |  | Receiving endpoint value. |
| `document_reference_id` | string | yes |  | The SBDH ``InstanceIdentifier`` of the source message this MLS reports on. |
| `response_code` | string | yes |  | "AB" (Acknowledged), "AP" (Accepted), or "RE" (Rejected). |
| `issue_time` | string | no | `''` | Optional ISO time string, e.g. "12:00:00Z". |
| `description` | string | no | `''` | Optional human-readable response text. |
| `status_reason_code` | string | no | `''` | Optional: "SV", "BV", "BW", or "FD" (required by the Schematron when response_code is "RE"). |

## `check_allowance_reason_code`

Check whether *code* is a recognized allowance reason code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_charge_reason_code`

Check whether *code* is a recognized charge reason code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_country_code`

Check whether *code* is a recognized ISO 3166-1 alpha-2 country code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_currency_code`

Check whether *code* is a recognized ISO 4217 currency code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_document_name_code`

Check whether *code* is a recognized UNCL1001 document name code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_document_type_id_in_codelist`

Check whether a (scheme, value) pair is a recognized Peppol document type identifier.

Requires EINVOICING_PEPPOL_CODELIST_DIR (see `list_participant_id_schemes`).
Searches all entries regardless of state, so a historical (deprecated
or removed) document type is still reported as found.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `scheme` | string | yes |  |  |
| `value` | string | yes |  |  |

## `check_eas_code`

Check whether *code* is a recognized Electronic Address Scheme code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_icd_code`

Check whether *code* is a recognized ISO 6523 ICD code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_item_type_code`

Check whether *code* is a recognized item type identification code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_mime_code`

Check whether *code* is a recognized MIME type for embedded attachments.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_participant_id_scheme_in_codelist`

Check whether a 4-digit ISO 6523 ICD code (e.g. "0208") is a recognized Peppol scheme.

Requires EINVOICING_PEPPOL_CODELIST_DIR (see `list_participant_id_schemes`).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `icd` | string | yes |  |  |

## `check_payment_means_code`

Check whether *code* is a recognized UNCL4461 payment means code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_process_id_in_codelist`

Check whether a (scheme, value) pair is a recognized Peppol process identifier.

Requires EINVOICING_PEPPOL_CODELIST_DIR (see `list_participant_id_schemes`).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `scheme` | string | yes |  |  |
| `value` | string | yes |  |  |

## `check_reference_qualifier_code`

Check whether *code* is a recognized UNCL1153 reference qualifier code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_vat_category_code`

Check whether *code* is a recognized UNCL5305 VAT category code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `check_vatex_code`

Check whether *code* is a recognized VATEX VAT exemption reason code.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `code` | string | yes |  |  |

## `generate_invoice_be`

Generate a valid UBL 2.1 Belgian e-invoice XML document from structured data.

Applies the correct customizationID and profileID for the selected Belgian
Peppol profile. The output XML is ready for submission to the Peppol network
or the Mercurius platform.

Returns a dict with:
- ``xml``: the generated UBL 2.1 XML string
- ``customization_id``: the UBL customizationID applied (BT-24)
- ``profile_id``: the UBL profileID applied (BT-23)

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `invoice_data` | object | yes |  | Invoice fields matching the BEInvoice schema |
| `profile` | string | no | `'peppol-bis-3'` | Target profile: 'peppol-bis-3' (default) or 'pint-eu' (EU PINT) |

## `get_en16931_codelist_version`

Report the CEF EN 16931 code-list release version(s) currently configured locally.

_No parameters._

## `get_invoice_types_be`

Return the supported Belgian e-invoice document types.

Includes invoice (380), credit note (381), and debit note (383) with their
UBL ``customizationID`` and ``profileID`` values for each supported profile
(Peppol BIS Billing 3.0).

_No parameters._

## `get_peppol_codelist_version`

Report the OpenPeppol eDEC code list release version(s) currently configured locally.

_No parameters._

## `list_allowance_reason_codes`

List allowance reason codes from the CEF EN 16931 code list.

_No parameters._

## `list_charge_reason_codes`

List charge reason codes from the CEF EN 16931 code list.

_No parameters._

## `list_country_codes`

List ISO 3166-1 alpha-2 country codes from the CEF EN 16931 code list.

_No parameters._

## `list_currency_codes`

List ISO 4217 currency codes from the CEF EN 16931 code list.

_No parameters._

## `list_document_name_codes`

List UNCL1001 document name codes from the CEF EN 16931 code list.

_No parameters._

## `list_document_type_ids`

List Peppol document type identifiers from the OpenPeppol eDEC code list.

Requires EINVOICING_PEPPOL_CODELIST_DIR (see `list_participant_id_schemes`).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `active_only` | boolean | no | `True` | When True (default), omit deprecated/removed entries. |

## `list_eas_codes`

List Electronic Address Scheme (EAS) codes from the CEF EN 16931 code list.

_No parameters._

## `list_icd_codes`

List ISO 6523 ICD codes from the CEF EN 16931 code list.

_No parameters._

## `list_item_type_codes`

List item type identification codes from the CEF EN 16931 code list.

_No parameters._

## `list_mime_codes`

List recognized MIME types for embedded attachments.

_No parameters._

## `list_participant_id_schemes`

List Peppol participant identifier (ICD) schemes from the OpenPeppol eDEC code list.

Requires EINVOICING_PEPPOL_CODELIST_DIR to point at a local copy of
the eDEC "Participant Identifier Schemes" GeneriCode export (not
bundled with this package, no confirmed redistribution rights, see
`mcp_einvoicing_core.peppol.codelists` module docstring).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `active_only` | boolean | no | `True` | When True (default), omit deprecated/removed entries. |

## `list_payment_means_codes`

List UNCL4461 payment means codes from the CEF EN 16931 code list.

_No parameters._

## `list_process_ids`

List Peppol process identifiers from the OpenPeppol eDEC code list.

Requires EINVOICING_PEPPOL_CODELIST_DIR (see `list_participant_id_schemes`).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `active_only` | boolean | no | `True` | When True (default), omit deprecated/removed entries. |

## `list_reference_qualifier_codes`

List UNCL1153 reference qualifier codes from the CEF EN 16931 code list.

_No parameters._

## `list_spis_use_case_ids`

List Peppol SPIS use case identifiers from the OpenPeppol eDEC code list.

Requires EINVOICING_PEPPOL_CODELIST_DIR (see `list_participant_id_schemes`).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `active_only` | boolean | no | `True` | When True (default), omit deprecated/removed entries. |

## `list_vat_category_codes`

List UNCL5305 VAT category codes from the CEF EN 16931 code list.

_No parameters._

## `list_vatex_codes`

List VATEX (VAT exemption reason) codes from the CEF EN 16931 code list.

_No parameters._

## `lookup_vat_be`

Look up a Belgian enterprise number against the BCE/KBO public database.

Accepts the number with or without the 'BE' prefix and with or without
dots/spaces.  Returns the enterprise's legal name, registered address,
legal form, status, and NACE activity codes.

Optionally set the ``BCE_API_KEY`` environment variable for authenticated
access to the full BCE dataset.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `vat_number` | string | yes |  | Belgian VAT/enterprise number, e.g. 'BE0123456789' or '0123456789' |

## `parse_ubl_invoice_be`

Parse a UBL 2.1 XML invoice into a structured dict.

Accepts a Peppol BIS Billing 3.0 or EU PINT UBL 2.1 document and
extracts the EN 16931 core field set (header, parties, lines, tax breakdown,
totals) plus Belgian extensions (OGM/VCS reference, endpoint scheme info).

Returns ``{"success": true, "invoice": {...}, "be_extensions": {...}, "warnings": []}``
on success, or ``{"success": false, "error": "..."}`` on parse failure.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `xml_content` | string | yes |  | Raw UBL 2.1 XML invoice content (Peppol BIS 3.0) |

## `peppol_directory_search`

Search the Peppol Directory for registered participants.

Public, unauthenticated search (no relation to SMP lookup). At least
one of q/participant/name/country/doctype must be supplied.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `q` | string | null | no | `None` | General purpose query term, matched across all fields. |
| `participant` | string | null | no | `None` | Exact match on a scheme-qualified participant ID (e.g. "iso6523-actorid-upis::0208:0123456789"). |
| `name` | string | null | no | `None` | Partial match on business entity name (min. 3 characters). |
| `country` | string | null | no | `None` | Exact match on ISO 3166-2 country code. |
| `doctype` | string | null | no | `None` | Exact match on a full document type identifier URN. |
| `result_page_index` | integer | no | `0` | 0-based result page index. |
| `result_page_count` | integer | no | `20` | Results per page. |
| `environment` | string | no | `'production'` | "production" or "test". |

## `peppol_get_service_endpoint`

Fetch the AS4 endpoint for a Peppol participant's document type.

Resolves the SMP hostname via DNS, then fetches service metadata for
*document_type_id*. If the SMP returns a redirect, the result's
`redirect_url` is set and `endpoint_url` is None; callers must not
follow more than one redirect hop (SMP 1.4.0 §3.2).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `identifier` | string | yes |  | Peppol participant ID or adaptable national identifier. |
| `document_type_id` | string | no | `'urn:oasis:names:specification:ubl:schema:xsd:Invoice-2::Invoice##urn:cen.eu:en16931:2017#compliant#urn:fdc:peppol.eu:2017:poacc:billing:3.0::2.1'` | Peppol document type identifier URN (default: BIS Billing 3.0 invoice). |
| `environment` | string | no | `'production'` | "production" or "test". |

## `peppol_lookup_participant`

Check whether a business is registered on the Peppol network.

Performs a DNS-over-HTTPS U-NAPTR lookup followed by an SMP
service-group request to determine registration status and the list
of supported document type identifiers.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `identifier` | string | yes |  | Peppol participant ID ("<scheme>:<value>") or a bare national identifier this server knows how to adapt (e.g. a VAT number, if a national identifier adapter is configured). |
| `environment` | string | no | `'production'` | "production" or "test". |

## `peppol_send`

Send a UBL/CII invoice to a Peppol participant via AS4.

Looks up the recipient's AS4 endpoint (SMP), builds the ebMS3/AS4
envelope, and transmits it using the supplied signing credentials.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `invoice_xml_base64` | string | yes |  | Base64-encoded UBL or CII invoice XML. |
| `recipient_identifier` | string | yes |  | Peppol participant ID or adaptable national identifier of the receiver. |
| `sender_id` | string | yes |  | Peppol AP identifier of the sender. |
| `certificate_path` | string | yes |  | Path to the PEM-encoded signing certificate. |
| `private_key_path` | string | yes |  | Path to the PEM-encoded private key. |
| `private_key_password` | string | no | `''` | Optional password for the private key. |
| `document_type_id` | string | no | `'urn:oasis:names:specification:ubl:schema:xsd:Invoice-2::Invoice##urn:cen.eu:en16931:2017#compliant#urn:fdc:peppol.eu:2017:poacc:billing:3.0::2.1'` | Peppol document type identifier URN (default: BIS Billing 3.0 invoice). |
| `environment` | string | no | `'test'` | "production" or "test". |

## `resolve_peppol_dns`

Resolve the SMP hostname for a Peppol participant via DNS only.

Performs the raw U-NAPTR (SML) lookup without fetching the SMP
service group, useful for diagnosing whether a participant is
registered in the SML independently of SMP reachability.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `identifier` | string | yes |  | Peppol participant ID or adaptable national identifier. |
| `environment` | string | no | `'production'` | "production" or "test". |

## `transform_to_ubl`

Convert a structured JSON invoice payload to UBL 2.1 XML.

Unlike ``generate_invoice_be``, this tool does not run validation after
transformation. Intended as a conversion step when the caller will validate
separately or submit directly to a platform that performs its own validation.

Returns a dict with:
- ``xml``: the generated UBL 2.1 XML string
- ``warnings``: list of non-fatal issues detected during transformation

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `data` | object | yes |  | Source invoice data matching the BEInvoice schema |

## `validate_eusr_report`

Validate a Peppol End User Statistics Report (EUSR) document.

Runs XSD structural validation, then Schematron business rules
(requires the ``[xslt2]`` optional extra).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `report_xml_base64` | string | yes |  | Base64-encoded EUSR XML document. |

## `validate_invoice_be`

Validate a UBL 2.1 XML invoice against Belgian business rules.

For 'pint-eu' with a rule folder configured: runs the official EU PINT
rules of the release that applies on exchange_date (1.1.1 up to
2027-03-07, 1.1.2 from 2027-03-08), from the folder named by
BE_PINT_EU_1_1_1_ARTEFACTS_DIR or BE_PINT_EU_1_1_2_ARTEFACTS_DIR.
metadata.scope is then "pint-eu". A configured folder that cannot be
used gives an invalid result, never a pass.
For 'peppol-bis-3', and 'pint-eu' without a rule folder: checks the CEN EN16931 base rules
(structural + arithmetic/totals, ~50 BR-* rules) via a compiled
Schematron. Does NOT check the Peppol-specific overlay (profile ID
registration, EndpointID scheme, narrowed code lists) — the result's
metadata.scope is "en16931-base-only", and a warning is included. This
is not a full Peppol BIS3 conformance check; a document that passes
may still be rejected by a real Peppol Access Point (no confirmed
OpenPeppol redistribution rights for the overlay rules).
For 'mercurius': applies the Mercurius-specific overlay rules only
(endpoint scheme, PO reference) — also not full EN16931/Peppol base
compliance.
Returns a structured result with per-rule error and warning messages.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `xml` | string | yes |  | Raw UBL 2.1 XML invoice content |
| `profile` | string | no | `'peppol-bis-3'` | Validation profile: 'peppol-bis-3' (default), 'pint-eu', or 'mercurius' |
| `exchange_date` | string | null | no | `None` | pint-eu only: date (YYYY-MM-DD) on which the document is sent, which selects the EU PINT rule release. Default: today |

## `validate_mls_message`

Validate a Peppol Message Level Status (MLS) document.

Runs the bundled MLS Schematron rules (requires the ``[xslt2]``
optional extra). No bespoke MLS XSD exists — full UBL 2.1 XSD
validation is out of scope.

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `mls_xml_base64` | string | yes |  | Base64-encoded MLS (UBL ApplicationResponse-2) XML. |

## `validate_tsr_report`

Validate a Peppol Transaction Statistics Report (TSR) document.

Runs XSD structural validation, then Schematron business rules
(requires the ``[xslt2]`` optional extra).

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `report_xml_base64` | string | yes |  | Base64-encoded TSR XML document. |
