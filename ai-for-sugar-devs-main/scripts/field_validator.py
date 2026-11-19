#!/usr/bin/env python3
"""Validate normalized annexure field specifications before code generation."""

from __future__ import annotations

import argparse
import json
import re
from datetime import date, datetime
from pathlib import Path
from typing import Any


SUPPORTED_TYPES = {
    "varchar", "text", "int", "decimal", "float", "currency", "date", "datetime",
    "bool", "enum", "multienum", "url", "phone", "email", "relate", "parent",
}
REQUIRED_FLAGS = ("required", "readonly", "audited", "importable", "reportable", "massupdate")
STANDARD_BEANS = {
    "accounts": "Account", "contacts": "Contact", "leads": "Lead", "opportunities": "Opportunity",
    "quotes": "Quote", "cases": "Case",
}


def field_key(field: dict[str, Any]) -> tuple[str, str]:
    return (str(field.get("module") or "").casefold(), str(field.get("field_name") or "").casefold())


def existing_field_matches(root: Path, module: str, field_name: str) -> bool:
    search_dirs = [
        root / "custom" / "Extension" / "modules" / module,
        root / "custom" / "modules" / module,
        root / "modules" / module,
    ]
    needle = re.compile(r"(?:['\"]|\b)" + re.escape(field_name.casefold()) + r"(?:['\"]|\b)")
    for directory in search_dirs:
        if not directory.is_dir():
            continue
        for path in directory.rglob("*.php"):
            try:
                if needle.search(path.read_text(encoding="utf-8", errors="ignore").casefold()):
                    return True
            except OSError:
                continue
    return False


def existing_panel_matches(root: Path, module: str, panel_name: str) -> bool:
    search_dirs = [
        root / "modules" / module / "clients" / "base" / "views",
        root / "custom" / "modules" / module / "clients" / "base" / "views",
        root / "custom" / "Extension" / "modules" / module / "Ext" / "Metadata",
        root / "custom" / "Extension" / "modules" / module / "Ext" / "Language",
    ]
    needle = panel_name.strip().casefold()
    for directory in search_dirs:
        if not directory.is_dir():
            continue
        for path in directory.rglob("*.php"):
            try:
                if needle in path.read_text(encoding="utf-8", errors="ignore").casefold():
                    return True
            except OSError:
                continue
    return False


def validate_spec(spec: dict[str, Any], existing_source: Path | None = None, sugar_version: str | None = None) -> dict[str, Any]:
    fields = spec.get("fields")
    if not isinstance(fields, list):
        fields = []
    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    duplicate_occurrences = 0
    seen: dict[tuple[str, str], int] = {}
    validated_fields: list[dict[str, Any]] = []

    for index, field in enumerate(fields):
        if not isinstance(field, dict):
            errors.append({"field_index": index, "code": "invalid_field_record", "message": "Field record must be a JSON object."})
            continue
        module = str(field.get("module") or "")
        name = str(field.get("field_name") or "")
        label = str(field.get("label") or "")
        key = field_key(field)
        item_errors: list[str] = []
        item_warnings: list[str] = []

        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", module):
            item_errors.append("Module name is missing or contains unsafe characters.")
        if not re.fullmatch(r"[a-z][a-z0-9_]*_c", name):
            item_errors.append("Custom field name must be lowercase snake case and end in _c.")
        if not label.strip():
            item_errors.append("Display label is required.")
        if field.get("type") not in SUPPORTED_TYPES:
            item_errors.append(f"Unsupported or missing Sugar field type: {field.get('source_type') or field.get('type')!r}.")
        for flag in REQUIRED_FLAGS:
            if not isinstance(field.get(flag), bool):
                item_errors.append(f"{flag} must be supplied as an explicit Yes/No value.")
        if field.get("type") in {"varchar", "text"}:
            length = field.get("length")
            if not isinstance(length, int) or length <= 0:
                item_errors.append("A positive database length is required for varchar/text fields; no default is guessed.")
        if field.get("type") in {"enum", "multienum", "parent"}:
            options = field.get("options")
            if not isinstance(options, list) or not options:
                item_errors.append("Dropdown/multiselect fields require at least one extracted option.")
            elif len({str(o.get('value', '')).casefold() for o in options if isinstance(o, dict)}) != len(options):
                item_errors.append("Dropdown option values must be unique.")
            elif field.get("default") is not None and str(field["default"]) not in {str(o.get("value")) for o in options if isinstance(o, dict)}:
                item_errors.append("Default value is not present in the supplied dropdown options.")
        default = field.get("default")
        if default is not None and field.get("type") in {"int", "decimal", "float", "currency"}:
            try:
                numeric = float(default)
                if field["type"] == "int" and not numeric.is_integer():
                    raise ValueError
            except (TypeError, ValueError):
                item_errors.append(f"Default value {default!r} is not valid for numeric type {field['type']}.")
        if default is not None and field.get("type") == "bool":
            normalized_default = str(default).strip().casefold()
            if normalized_default not in {"yes", "no", "y", "n", "true", "false", "1", "0"}:
                item_errors.append(f"Default value {default!r} is not a recognized boolean value.")
        if default is not None and field.get("type") == "date":
            try:
                date.fromisoformat(str(default)[:10])
            except ValueError:
                item_errors.append(f"Default value {default!r} is not a valid ISO date.")
        if default is not None and field.get("type") == "datetime":
            try:
                datetime.fromisoformat(str(default))
            except ValueError:
                item_errors.append(f"Default value {default!r} is not a valid ISO datetime.")
        if field.get("type") == "relate":
            for key in ("related_module", "related_field", "relate_id_field"):
                if not field.get(key):
                    item_errors.append(f"Relate fields require an explicit {key} mapping.")
        if field.get("type") == "parent":
            for key in ("parent_types", "parent_type_field", "parent_id_field"):
                if not field.get(key):
                    item_errors.append(f"Parent fields require an explicit {key} mapping.")
        if isinstance(field.get("readonly"), bool) and isinstance(field.get("editable"), bool) and field["readonly"] == field["editable"]:
            item_errors.append("Read Only and Editable flags conflict; they must express opposite states.")
        targets = field.get("layout_targets") or {}
        record_targets = [targets.get(key) for key in ("create", "edit", "detail") if targets.get(key) is not None]
        if record_targets and any(record_targets) and not all(record_targets):
            item_errors.append("Create/Edit/Detail visibility differs, but Sidecar uses one shared record view; provide a target-specific supported layout source before packaging.")

        if key in seen:
            duplicate_occurrences += 1
            item_errors.append(f"Duplicate field specification; first occurrence is field row index {seen[key]}.")
        else:
            seen[key] = index

        candidate = str(field.get("source_module_candidate") or "")
        if field.get("module_source") == "command_line_override" and candidate and candidate.casefold() != module.casefold():
            item_warnings.append(f"Target module '{module}' was explicitly overridden; source worksheet/module candidate is '{candidate}'. Confirm the mapping.")

        if existing_source is None:
            item_warnings.append("Existing Sugar field check was not run because no SugarCRM source root was supplied.")
            if field.get("tab") or field.get("panel"):
                item_warnings.append("Existing module layouts were not supplied; requested tab/panel placement cannot be verified.")
        elif module and name and existing_field_matches(existing_source, module, name):
            item_errors.append("Field name already appears in the supplied SugarCRM source for this module.")
        elif existing_source is not None and field.get("panel") and not existing_panel_matches(existing_source, module, str(field["panel"])):
            item_warnings.append(f"Requested panel {field['panel']!r} was not found in supplied metadata; generated extension will add a panel if it cannot match one at runtime.")

        if field.get("layout_targets") is None:
            item_errors.append("Layout targets are not specified.")
        if item_errors:
            errors.append({"field_index": index, "module": module, "field_name": name, "code": "field_validation_failed", "messages": item_errors})
        if item_warnings:
            warnings.append({"field_index": index, "module": module, "field_name": name, "code": "unresolved_configuration", "messages": item_warnings})
        validated_fields.append(field)

    if not sugar_version:
        warnings.append({"code": "target_version_unverified", "messages": ["SugarCRM version/edition was not supplied; manifest compatibility is based on the repository's documented regex and is not target-instance verification."]})

    valid_count = max(0, len(fields) - len(errors))
    return {
        "schema_version": 1,
        "source_file": spec.get("source_file"),
        "summary": {
            "fields_total": len(fields),
            "successful_field_count": valid_count,
            "duplicate_field_count": duplicate_occurrences,
            "invalid_field_count": len(errors),
            "unresolved_configuration_count": sum(len(item.get("messages", [])) for item in warnings),
            "status": "passed_with_warnings" if not errors and warnings else ("passed" if not errors else "failed"),
        },
        "field_errors": errors,
        "unresolved_configuration": warnings,
        "reader_warnings": spec.get("reader_warnings", []),
        "sugar_version_checked": sugar_version,
        "existing_source_checked": str(existing_source.resolve()) if existing_source else None,
        "validated_fields": validated_fields,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path, help="Normalized JSON field specification")
    parser.add_argument("--report", type=Path, help="Write validation JSON report (stdout if omitted)")
    parser.add_argument("--existing-source", type=Path, help="SugarCRM source root to check for existing field definitions")
    parser.add_argument("--sugar-version", help="Target SugarCRM version, for report traceability")
    args = parser.parse_args()
    spec = json.loads(args.spec.read_text(encoding="utf-8"))
    result = validate_spec(spec, args.existing_source, args.sugar_version)
    encoded = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(encoded, encoding="utf-8")
    else:
        print(encoded, end="")
    return 0 if result["summary"]["invalid_field_count"] == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
