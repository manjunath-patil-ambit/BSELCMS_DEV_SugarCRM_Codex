#!/usr/bin/env python3
"""Read SugarCRM field annexures into a normalized JSON specification."""

from __future__ import annotations

import argparse
import json
import re
from datetime import date, datetime, time
from pathlib import Path
from typing import Any

from openpyxl import load_workbook


ALIASES = {
    "module": {"module", "module name", "target module", "sugar module"},
    "field_name": {"db name", "database name", "database field name", "db field name", "field name", "field api name", "column name", "db column name", "technical name"},
    "label": {"display name", "field label", "label", "display label"},
    "type": {"data type", "field type", "type"},
    "required": {"is mandatory", "mandatory", "required", "is required"},
    "readonly": {"is read only", "read only", "readonly", "read only field"},
    "audited": {"audit", "audited", "is audited"},
    "importable": {"is import allowed", "import allowed", "importable", "allow import"},
    "reportable": {"reportable", "is reportable"},
    "massupdate": {"is mass update", "mass update", "massupdate", "mass update allowed"},
    "merge": {"merge", "merge allowed", "is merge"},
    "default": {"default", "default value"},
    "length": {"db length", "database length", "length", "max length", "field length", "size"},
    "help_text": {"any help text", "help text", "help", "description"},
    "tab": {"tab name", "tab", "layout tab"},
    "panel": {"panel name", "panel", "section name", "section"},
    "options": {"dropdown values", "drop down values", "enum values", "options", "list values", "dropdown options"},
    "related_module": {"related module", "relate module", "module to relate"},
    "related_field": {"related field", "relate field", "related name field"},
    "relate_id_field": {"relate id field", "related id field", "id field name"},
    "parent_type_field": {"parent type field", "type field name"},
    "parent_id_field": {"parent id field", "parent record id field"},
    "parent_types": {"parent types", "allowed parent modules", "parent module values"},
    "visible": {"visible", "is visible", "field visibility", "show field"},
    "editable": {"editable", "is editable", "allow editing"},
    "create": {"create", "create layout", "include in create", "create view"},
    "edit": {"edit", "edit layout", "include in edit", "edit view"},
    "detail": {"detail", "detail layout", "include in detail", "detail view"},
    "list": {"list", "list layout", "include in list", "list view"},
}

TYPE_MAP = {
    "varchar": "varchar", "string": "varchar", "char": "varchar",
    "text": "text", "textarea": "text", "long text": "text",
    "integer": "int", "int": "int", "decimal": "decimal", "float": "float",
    "currency": "currency", "date": "date", "datetime": "datetime",
    "date time": "datetime", "boolean": "bool", "bool": "bool", "checkbox": "bool",
    "dropdown": "enum", "drop down": "enum", "enum": "enum", "picklist": "enum",
    "multiselect": "multienum", "multi select": "multienum", "multienum": "multienum",
    "url": "url", "phone": "phone", "email": "email", "relate": "relate", "parent": "parent",
}

DEFAULT_LAYOUTS = ["create", "edit", "detail", "list"]
NA_VALUES = {"n/a", "na", "not applicable", "none", "-"}


def normalize_header(value: Any) -> str:
    return re.sub(r"[^a-z0-9 ]", " ", str(value or "").casefold()).strip().replace("_", " ")


def clean_value(value: Any) -> Any:
    if value is None:
        return None
    if isinstance(value, (date, datetime, time)):
        return value.isoformat()
    if isinstance(value, str):
        value = value.strip()
        if value.casefold() in NA_VALUES or value == "":
            return None
        if value.startswith("="):
            return None
    return value


def parse_bool(value: Any) -> bool | None:
    value = clean_value(value)
    if value is None:
        return None
    if isinstance(value, bool):
        return value
    if isinstance(value, (int, float)) and value in (0, 1):
        return bool(value)
    key = str(value).strip().casefold()
    if key in {"yes", "y", "true", "1", "allowed", "enabled"}:
        return True
    if key in {"no", "n", "false", "0", "not allowed", "disabled"}:
        return False
    return None


def split_options(value: Any) -> list[dict[str, str]]:
    value = clean_value(value)
    if value is None:
        return []
    if isinstance(value, (list, tuple)):
        raw_items = list(value)
    else:
        raw_items = re.split(r"[\n;,|]+", str(value))
    options: list[dict[str, str]] = []
    for raw in raw_items:
        item = str(raw).strip()
        if not item:
            continue
        if "=" in item:
            key, label = item.split("=", 1)
        else:
            key = label = item
        key, label = key.strip(), label.strip()
        if key:
            options.append({"value": key, "label": label or key})
    return options


def get_merged_values(sheet) -> list[list[Any]]:
    """Return worksheet values with merged-cell anchors propagated over their ranges."""
    values = [[cell.value for cell in row] for row in sheet.iter_rows()]
    for merged in sheet.merged_cells.ranges:
        anchor = values[merged.min_row - 1][merged.min_col - 1]
        for row in range(merged.min_row - 1, merged.max_row):
            for col in range(merged.min_col - 1, merged.max_col):
                values[row][col] = anchor
    return values


def header_map(rows: list[list[Any]]) -> tuple[int, dict[int, str]] | None:
    alias_to_key = {normalize_header(alias): key for key, aliases in ALIASES.items() for alias in aliases}
    best: tuple[int, dict[int, str]] | None = None
    for row_index, row in enumerate(rows[:30]):
        mapped = {
            col: alias_to_key[normalize_header(value)]
            for col, value in enumerate(row)
            if normalize_header(value) in alias_to_key
        }
        score = len(set(mapped.values()))
        if "field_name" in mapped.values() and "type" in mapped.values() and score >= 3:
            if best is None or score > len(set(best[1].values())):
                best = (row_index, mapped)
    return best


def field_rows(rows: list[list[Any]], start: int, columns: dict[int, str]) -> list[tuple[int, dict[str, Any]]]:
    output = []
    for index in range(start, len(rows)):
        row = rows[index]
        item = {key: clean_value(row[col] if col < len(row) else None) for col, key in columns.items()}
        if item.get("field_name") is not None:
            output.append((index, item))
    return output


def extract_option_block(rows: list[list[Any]], columns: dict[int, str], start: int, next_field: int | None, label: Any) -> list[dict[str, str]]:
    option_col = next((col for col, key in columns.items() if key == "options"), None)
    if option_col is not None:
        direct = split_options(rows[start][option_col] if option_col < len(rows[start]) else None)
        if direct:
            return direct

    label_key = normalize_header(label)
    upper = next_field if next_field is not None else len(rows)
    marker_index = None
    marker_col = None
    for r in range(start + 1, upper):
        nonempty = [(c, clean_value(v)) for c, v in enumerate(rows[r]) if clean_value(v) is not None]
        if len(nonempty) != 1:
            continue
        c, v = nonempty[0]
        text = normalize_header(v)
        if text == label_key or text in {"dropdown values", "drop down values", "options", "values", "enum values"}:
            marker_index, marker_col = r, c
            break
    if marker_index is None or marker_col is None:
        return []

    collected: list[str] = []
    for r in range(marker_index + 1, upper):
        nonempty = [clean_value(v) for v in rows[r] if clean_value(v) is not None]
        if not nonempty:
            break
        if len(nonempty) != 1:
            break
        collected.append(str(nonempty[0]).strip())
    return split_options(collected)


def normalize_field(sheet_name: str, row_index: int, item: dict[str, Any], options: list[dict[str, str]], module_override: str | None) -> dict[str, Any]:
    raw_type = str(item.get("type") or "").strip()
    type_key = normalize_header(raw_type)
    field_type = TYPE_MAP.get(type_key)
    if field_type == "parent" and not options:
        options = split_options(item.get("parent_types"))
    explicit_module = item.get("module")
    source_module = explicit_module or sheet_name
    target_module = explicit_module or module_override or sheet_name
    raw_len = item.get("length")
    length = None
    if raw_len is not None:
        try:
            length = int(raw_len)
        except (TypeError, ValueError):
            length = raw_len

    layouts: dict[str, bool | None] = {}
    for key in ("create", "edit", "detail", "list"):
        layouts[key] = parse_bool(item.get(key)) if key in item and item.get(key) is not None else None
    visible = parse_bool(item.get("visible"))
    if visible is False:
        layouts = {key: False for key in DEFAULT_LAYOUTS}

    return {
        "module": target_module,
        "module_source": "module_column" if explicit_module else ("command_line_override" if module_override else "worksheet_title"),
        "source_module_candidate": str(source_module),
        "worksheet": sheet_name,
        "source_row": row_index + 1,
        "field_name": str(item.get("field_name") or "").strip(),
        "label": str(item.get("label") or "").strip(),
        "type": field_type,
        "source_type": raw_type,
        "required": parse_bool(item.get("required")),
        "readonly": parse_bool(item.get("readonly")),
        "editable": parse_bool(item.get("editable")),
        "visible": visible,
        "audited": parse_bool(item.get("audited")),
        "importable": parse_bool(item.get("importable")),
        "reportable": parse_bool(item.get("reportable")),
        "massupdate": parse_bool(item.get("massupdate")),
        "merge": parse_bool(item.get("merge")),
        "default": item.get("default"),
        "length": length,
        "help_text": item.get("help_text"),
        "tab": item.get("tab"),
        "panel": item.get("panel"),
        "options": options,
        "related_module": item.get("related_module"),
        "related_field": item.get("related_field"),
        "relate_id_field": item.get("relate_id_field"),
        "parent_type_field": item.get("parent_type_field"),
        "parent_id_field": item.get("parent_id_field"),
        "parent_types": [option["value"] for option in split_options(item.get("parent_types"))] if item.get("parent_types") else [],
        "layout_targets": {key: (layouts[key] if layouts[key] is not None else True) for key in DEFAULT_LAYOUTS},
        "layout_source": "annexure" if any(layouts.values()) or any(v is False for v in layouts.values()) else "framework_default",
        "raw_flags": {key: item.get(key) for key in ("required", "readonly", "audited", "importable", "reportable", "massupdate", "merge")},
        "source_columns": item.get("source_columns", {}),
    }


def read_annexure(path: Path, module_override: str | None = None) -> dict[str, Any]:
    workbook = load_workbook(path, read_only=False, data_only=False)
    fields: list[dict[str, Any]] = []
    warnings: list[str] = []
    for sheet in workbook.worksheets:
        rows = get_merged_values(sheet)
        found = header_map(rows)
        if found is None:
            if any(any(clean_value(v) is not None for v in row) for row in rows):
                warnings.append(f"Worksheet '{sheet.title}' has content but no recognizable field header; it was skipped.")
            continue
        header_row, columns = found
        records = field_rows(rows, header_row + 1, columns)
        if not records:
            warnings.append(f"Worksheet '{sheet.title}' has a header but no field records.")
            continue
        for position, (row_index, item) in enumerate(records):
            source_row = rows[row_index]
            source_columns = {}
            for col, header in enumerate(rows[header_row]):
                if clean_value(header) is not None:
                    source_columns[str(header).strip()] = clean_value(source_row[col] if col < len(source_row) else None)
            item["source_columns"] = source_columns
            if any(isinstance(value, str) and value.startswith("=") for value in rows[row_index]):
                warnings.append(f"Worksheet '{sheet.title}' row {row_index + 1} contains formulas; formula results are not evaluated.")
            next_row = records[position + 1][0] if position + 1 < len(records) else None
            options = split_options(item.get("options"))
            if not options and TYPE_MAP.get(normalize_header(item.get("type"))) in {"enum", "multienum", "parent"}:
                options = extract_option_block(rows, columns, row_index, next_row, item.get("label"))
            if item.get("parent_types") is None and options and TYPE_MAP.get(normalize_header(item.get("type"))) == "parent":
                item["parent_types"] = ",".join(option["value"] for option in options)
            field = normalize_field(sheet.title, row_index, item, options, module_override)
            fields.append(field)

    workbook.close()
    for field in fields:
        if field["type"] in {"enum", "multienum"} and not field["options"]:
            warnings.append(f"{field['module']}.{field['field_name']} has no extracted dropdown values.")

    return {
        "schema_version": 1,
        "source_file": path.name,
        "module_override": module_override,
        "layout_targets_default": DEFAULT_LAYOUTS,
        "fields": fields,
        "reader_warnings": warnings,
        "fields_total": len(fields),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("annexure", type=Path, help="Source .xlsx annexure")
    parser.add_argument("--output", type=Path, help="Write normalized JSON to this path (stdout if omitted)")
    parser.add_argument("--module", help="Explicit target module override; recorded in the JSON")
    args = parser.parse_args()
    if args.annexure.suffix.casefold() != ".xlsx":
        parser.error("Only .xlsx files are supported")
    spec = read_annexure(args.annexure, args.module)
    encoded = json.dumps(spec, ensure_ascii=False, indent=2) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(encoded, encoding="utf-8")
    else:
        print(encoded, end="")
    return 0 if spec["fields_total"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
