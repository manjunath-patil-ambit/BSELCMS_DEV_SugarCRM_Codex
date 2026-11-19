#!/usr/bin/env python3
"""Generate and validate a module-scoped SugarCRM field MLP from an annexure."""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import shutil
import tempfile
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

try:
    from annexure_reader import read_annexure
    from field_validator import STANDARD_BEANS, validate_spec
except ImportError:  # Supports importing scripts.package_builder in tests.
    from scripts.annexure_reader import read_annexure
    from scripts.field_validator import STANDARD_BEANS, validate_spec


SUGAR_VERSION_REGEX = r"(26|25|14)\..*$"
FLAVORS = ["ENT", "ULT", "PRO"]
PHP_TYPES_WITH_LENGTH = {"varchar", "text"}
VARDESK_PROPERTIES = {
    "required": "required", "readonly": "readonly", "audited": "audited",
    "reportable": "reportable", "importable": "importable", "massupdate": "massupdate",
}


def php_string(value: Any) -> str:
    return "'" + str(value).replace("\\", "\\\\").replace("'", "\\'") + "'"


def php_bool(value: bool) -> str:
    return "true" if value else "false"


def php_value(value: Any) -> str:
    if value is None:
        return "null"
    if isinstance(value, bool):
        return php_bool(value)
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, list):
        return "[" + ", ".join(php_value(item) for item in value) + "]"
    if isinstance(value, dict):
        return "[" + ", ".join(f"{php_value(key)} => {php_value(val)}" for key, val in value.items()) + "]"
    return php_string(value)


def git_diff_summary(repository: Path) -> dict[str, Any]:
    if not (repository / ".git").exists():
        return {"status": "unavailable", "summary": "No .git directory exists; status, branch, and diff are unavailable. No repository was initialized."}
    git = shutil.which("git")
    if not git:
        return {"status": "unavailable", "summary": "Git metadata exists, but the Git executable is unavailable on PATH."}
    def run(args: list[str]) -> str:
        result = subprocess.run([git, "-C", str(repository), *args], capture_output=True, text=True, check=False)
        return result.stdout.strip() if result.returncode == 0 else result.stderr.strip()
    return {
        "status": "available",
        "working_tree": run(["status", "--short", "--branch"]),
        "diff_stat": run(["diff", "--stat"]),
        "changed_paths": run(["diff", "--name-status"]),
    }


def label_key(field_name: str) -> str:
    return "LBL_" + re.sub(r"[^A-Z0-9]+", "_", field_name.upper()).strip("_")


def enum_list_name(field_name: str) -> str:
    return re.sub(r"_c$", "", field_name) + "_list"


def validate_semver(version: str) -> bool:
    return re.fullmatch(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?", version) is not None


def package_stem(prefix: str, module: str, version: str) -> str:
    safe_prefix = re.sub(r"[^A-Za-z0-9]+", "_", prefix).strip("_")
    safe_module = re.sub(r"[^A-Za-z0-9_]+", "_", module)
    return f"{safe_prefix}_{safe_module}_{version.replace('.', '_').replace('-', '_').replace('+', '_')}"


def package_id(prefix: str, module: str) -> str:
    safe_prefix = re.sub(r"[^A-Za-z0-9]+", "_", prefix).strip("_")
    safe_module = re.sub(r"[^A-Za-z0-9_]+", "_", module)
    return f"{safe_prefix}_{safe_module}"


def generate_vardef(module: str, bean: str, field: dict[str, Any]) -> str:
    name = field["field_name"]
    key = label_key(name)
    properties: dict[str, Any] = {
        "name": name,
        "vname": key,
        "type": field["type"],
        "source": "custom_fields",
    }
    if field.get("length") is not None and field["type"] in PHP_TYPES_WITH_LENGTH:
        properties["len"] = field["length"]
    if field["type"] in {"enum", "multienum"}:
        properties["options"] = enum_list_name(name)
    elif field["type"] == "relate":
        properties["module"] = field["related_module"]
        properties["rname"] = field["related_field"]
        properties["id_name"] = field["relate_id_field"]
    elif field["type"] == "parent":
        properties["options"] = enum_list_name(name)
        properties["type_name"] = field["parent_type_field"]
        properties["id_name"] = field["parent_id_field"]
    for source, target in VARDESK_PROPERTIES.items():
        if isinstance(field.get(source), bool):
            properties[target] = field[source]
    if field.get("editable") is False:
        properties["readonly"] = True
    if field.get("default") is not None:
        properties["default"] = field["default"]
    if field.get("merge") is not None:
        properties["duplicate_merge"] = "enabled" if field["merge"] else "disabled"

    lines = ["<?php", f"// Generated for {module}.{name}; source: custom field annexure.", f"$dictionary[{php_string(bean)}]['fields'][{php_string(name)}] = ["]
    lines.extend(f"    {php_string(prop)} => {php_value(value)}," for prop, value in properties.items())
    lines.append("];\n")
    return "\n".join(lines)


def generate_module_language(module: str, fields: list[dict[str, Any]]) -> str:
    lines = ["<?php", f"// Generated module labels for {module}."]
    for field in fields:
        key = label_key(field["field_name"])
        lines.append(f"$mod_strings[{php_string(key)}] = {php_string(field['label'])};")
        if field.get("help_text"):
            lines.append(f"$mod_strings[{php_string(key + '_HELP')}] = {php_string(field['help_text'])};")
    return "\n".join(lines) + "\n"


def generate_application_language(fields: list[dict[str, Any]]) -> str | None:
    enum_fields = [field for field in fields if field["type"] in {"enum", "multienum", "parent"}]
    if not enum_fields:
        return None
    lines = ["<?php", "// Generated application-scope enum lists."]
    for field in enum_fields:
        choices = {"": ""}
        for option in field["options"]:
            choices[option["value"]] = option["label"]
        lines.append(f"$app_list_strings[{php_string(enum_list_name(field['field_name']))}] = {php_value(choices)};")
    return "\n".join(lines) + "\n"


def php_layout_extension(module: str, field: dict[str, Any], view: str) -> str:
    """Emit an additive, idempotent view metadata extension; it never replaces whole viewdefs."""
    name = field["field_name"]
    label = label_key(name)
    panel = str(field.get("panel") or "")
    panel_label = panel or "Additional Fields"
    panel_name = "panel_" + re.sub(r"[^a-z0-9]+", "_", panel_label.casefold()).strip("_")
    readonly = field.get("readonly") is True or field.get("editable") is False
    target = "record" if view == "record" else "list"
    block = """<?php
// Additive metadata extension generated from an approved annexure.
$view =& $viewdefs[%s]['base']['view'][%s];
if (!isset($view['panels']) || !is_array($view['panels'])) {
    $view['panels'] = [];
}
$targetPanelName = %s;
$targetPanelLabel = %s;
$fieldName = %s;
$fieldDefinition = ['name' => $fieldName, 'label' => %s%s];
$fieldPresent = false;
$panelFound = false;
foreach ($view['panels'] as &$panel) {
    if (!is_array($panel)) {
        continue;
    }
    $panelIdentity = strtolower((string) ($panel['name'] ?? '') . ' ' . (string) ($panel['label'] ?? ''));
    if (strpos($panelIdentity, strtolower($targetPanelName)) === false
        && strpos($panelIdentity, strtolower($targetPanelLabel)) === false) {
        continue;
    }
    $panelFound = true;
    if (!isset($panel['fields']) || !is_array($panel['fields'])) {
        $panel['fields'] = [];
    }
    foreach ($panel['fields'] as $existingField) {
        $existingName = is_array($existingField) ? ($existingField['name'] ?? '') : $existingField;
        if ($existingName === $fieldName) {
            $fieldPresent = true;
            break;
        }
    }
    if (!$fieldPresent) {
        $panel['fields'][] = $fieldDefinition;
    }
    break;
}
unset($panel);
if (!$panelFound) {
    $view['panels'][] = [
        'name' => $targetPanelName,
        'label' => $targetPanelLabel,
        'columns' => 2,
        'fields' => [$fieldDefinition],
    ];
}
""" % (
        php_string(module), php_string(target), php_string(panel_name), php_string(panel_label),
        php_string(name), php_string(label), ", 'readonly' => true" if readonly else "",
    )
    return block


def generated_files(module: str, bean: str, fields: list[dict[str, Any]], package_key: str) -> dict[str, str]:
    files: dict[str, str] = {}
    for field in fields:
        safe_name = field["field_name"]
        vardef = f"custom/Extension/modules/{module}/Ext/Vardefs/{safe_name}.php"
        files[vardef] = generate_vardef(module, bean, field)

    module_language = f"custom/Extension/modules/{module}/Ext/Language/en_us.{package_key}.php"
    files[module_language] = generate_module_language(module, fields)
    app_language = generate_application_language(fields)
    if app_language:
        files[f"custom/Extension/application/Ext/Language/en_us.{package_key}.php"] = app_language

    record_fields = [field for field in fields if any(field["layout_targets"].get(key, False) for key in ("create", "edit", "detail"))]
    list_fields = [field for field in fields if field["layout_targets"].get("list", False)]
    if record_fields:
        for field in record_fields:
            path = f"custom/Extension/modules/{module}/Ext/Metadata/views/record_{field['field_name']}.php"
            files[path] = php_layout_extension(module, field, "record")
    if list_fields:
        for field in list_fields:
            path = f"custom/Extension/modules/{module}/Ext/Metadata/views/list_{field['field_name']}.php"
            files[path] = php_layout_extension(module, field, "list")
    return files


def manifest_php(package_id: str, package_name: str, version: str, entries: dict[str, str]) -> str:
    copy_defs = []
    language_defs = []
    for source in sorted(entries):
        archive_source = f"<basepath>/src/{source}"
        if source.startswith("custom/Extension/application/Ext/Language/"):
            language_defs.append({"from": archive_source, "to_module": "application", "language": "en_us"})
        else:
            match = re.match(r"custom/Extension/modules/([^/]+)/Ext/Language/", source)
            if match:
                language_defs.append({"from": archive_source, "to_module": match.group(1), "language": "en_us"})
            else:
                copy_defs.append({"from": archive_source, "to": source})
    manifest = {
        "id": package_id,
        "name": package_name,
        "description": f"Custom field and additive layout extension for {package_name}.",
        "version": version,
        "author": "BSELCMS",
        "is_uninstallable": "true",
        "published_date": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        "type": "module",
        "acceptable_sugar_versions": {"exact_matches": [], "regex_matches": [SUGAR_VERSION_REGEX]},
        "acceptable_sugar_flavors": FLAVORS,
    }
    installdefs = {"id": package_id, "copy": copy_defs, "language": language_defs}
    return "<?php\n$manifest = " + php_value(manifest) + ";\n$installdefs = " + php_value(installdefs) + ";\n"


def infer_bean_name(module: str, existing_source: Path | None) -> str | None:
    if existing_source is None:
        return None
    matches: set[str] = set()
    for directory in (existing_source / "modules" / module, existing_source / "custom" / "modules" / module):
        if not directory.is_dir():
            continue
        for path in directory.rglob("*.php"):
            try:
                source = path.read_text(encoding="utf-8", errors="ignore")
            except OSError:
                continue
            matches.update(re.findall(r"\bclass\s+([A-Za-z][A-Za-z0-9_]*)\s+extends\s+(?:SugarBean|Basic)\b", source))
    return next(iter(matches)) if len(matches) == 1 else None


def _build_package_from_spec(annexure: Path, source_spec: dict[str, Any], module: str, version: str,
                             output_root: Path, bean_name: str | None = None,
                             existing_source: Path | None = None, sugar_version: str | None = None,
                             prefix: str = "BSE") -> dict[str, Any]:
    if not validate_semver(version):
        raise ValueError("Version must be semantic version X.Y.Z (optional prerelease/build metadata); path characters are not allowed.")
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", module):
        raise ValueError("Module name contains unsupported path or identifier characters.")
    bean = bean_name or STANDARD_BEANS.get(module.casefold()) or infer_bean_name(module, existing_source)
    if not bean or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", bean):
        raise ValueError(f"Bean class name must be supplied for custom module {module!r}.")

    spec = dict(source_spec)
    spec["fields"] = list(source_spec.get("fields", []))
    module_fields = [field for field in spec["fields"] if field["module"] == module]
    if not module_fields:
        raise ValueError(f"No field specifications resolved for target module {module!r}.")
    spec["fields"] = module_fields
    report = validate_spec(spec, existing_source=existing_source, sugar_version=sugar_version)
    if report["summary"]["invalid_field_count"]:
        raise ValueError(f"Field validation failed ({report['summary']['invalid_field_count']} invalid field records); see the validation report.")

    stem = package_stem(prefix, module, version)
    package_key = package_id(prefix, module)
    package_dir = output_root / module
    archive_path = package_dir / f"{stem}.zip"
    report_dir = package_dir / "reports" / stem
    if archive_path.exists() or report_dir.exists():
        raise FileExistsError(f"Refusing to overwrite existing package version or reports: {archive_path}")

    package_dir.mkdir(parents=True, exist_ok=True)
    files = generated_files(module, bean, module_fields, package_key)
    package_name = f"{prefix} {module} Custom Fields"
    manifest = manifest_php(package_key, package_name, version, files)

    with tempfile.TemporaryDirectory(prefix="sugar_mlp_", dir=package_dir) as temp:
        staging = Path(temp)
        staged_zip = staging / archive_path.name
        staged_report = staging / "reports" / stem
        for relative, content in files.items():
            destination = staging / "src" / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            destination.write_text(content, encoding="utf-8", newline="\n")
        with zipfile.ZipFile(staged_zip, "x", compression=zipfile.ZIP_DEFLATED) as archive:
            for source in sorted((staging / "src").rglob("*")):
                if source.is_file():
                    archive.write(source, source.relative_to(staging).as_posix())
            archive.writestr("manifest.php", manifest)

        validation = validate_zip(staged_zip, module, version, package_key, files, module_fields)
        if not validation["valid"]:
            raise RuntimeError("Generated ZIP failed validation: " + "; ".join(validation["errors"]))

        staged_report.mkdir(parents=True, exist_ok=False)
        (staged_report / "field_specification.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (staged_report / "field_validation_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        summary = {
            "package": package_name,
            "package_id": package_key,
            "version": version,
            "module": module,
            "bean_class": bean,
            "package_path": str(archive_path.resolve()),
            "reports_path": str(report_dir.resolve()),
            "source_annexure": annexure.name,
            "fields_total": len(module_fields),
            "successful_field_count": report["summary"]["successful_field_count"],
            "duplicate_field_count": report["summary"]["duplicate_field_count"],
            "invalid_field_count": report["summary"]["invalid_field_count"],
            "unresolved_configuration_count": report["summary"]["unresolved_configuration_count"],
            "package_validation": validation,
            "git_diff_summary": git_diff_summary(Path(__file__).resolve().parent.parent),
            "quick_repair_and_rebuild": "Required after Module Loader installation so Extension Framework vardefs, language, and metadata are compiled.",
            "manual_actions": [
                f"Confirm the annexure field belongs on {module} before a live install.",
                "Confirm target SugarCRM version/edition and inspect the field for an existing definition in the target instance.",
                "Install only in a non-production instance, then run Admin > Repair > Quick Repair and Rebuild.",
                f"Verify {module} create/edit/detail and list views, dropdown options, and database column in Sugar Studio/runtime.",
            ],
            "runtime_installation_verified": False,
        }
        (staged_report / "implementation_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        (staged_report / "installation_notes.md").write_text(
            f"# Installation notes\n\nPackage: `{package_name}`\n\n"
            f"Install `{archive_path.name}` through **Admin → Module Loader** in a non-production SugarCRM instance. "
            "Run **Admin → Repair → Quick Repair and Rebuild** after installation. Verify the field, enum values, and record/list layouts in the target SugarCRM version. "
            "The module mapping and target runtime have not been verified against a live instance.\n",
            encoding="utf-8",
        )

        if archive_path.exists() or report_dir.exists():
            raise FileExistsError(f"Refusing to overwrite existing package version or reports: {archive_path}")
        report_dir.parent.mkdir(parents=True, exist_ok=True)
        staged_report.rename(report_dir)
        try:
            staged_zip.rename(archive_path)
        except Exception:
            shutil.rmtree(report_dir, ignore_errors=True)
            raise
    return summary


def build_package(annexure: Path, module: str, version: str, output_root: Path, bean_name: str | None = None,
                  existing_source: Path | None = None, sugar_version: str | None = None, prefix: str = "BSE") -> dict[str, Any]:
    spec = read_annexure(annexure, module_override=module)
    return _build_package_from_spec(annexure, spec, module, version, output_root, bean_name,
                                   existing_source, sugar_version, prefix)


def build_packages(annexure: Path, version: str, output_root: Path, module: str | None = None,
                   bean_name: str | None = None, bean_map: dict[str, str] | None = None,
                   existing_source: Path | None = None, sugar_version: str | None = None,
                   prefix: str = "BSE") -> list[dict[str, Any]]:
    spec = read_annexure(annexure, module_override=module)
    modules = [module] if module else sorted({str(field.get("module") or "") for field in spec["fields"] if field.get("module")})
    if not modules:
        raise ValueError("No target modules could be identified in the annexure; supply --module explicitly.")

    resolved_beans: dict[str, str] = {}
    for target in modules:
        candidate = (bean_map or {}).get(target) or (bean_name if len(modules) == 1 else None)
        candidate = candidate or STANDARD_BEANS.get(target.casefold()) or infer_bean_name(target, existing_source)
        if not candidate or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", candidate):
            raise ValueError(f"Bean class for module {target!r} is unresolved; supply --bean-name/--bean-map or an existing-source root containing its bean class.")
        target_fields = [field for field in spec["fields"] if field["module"] == target]
        if not target_fields:
            raise ValueError(f"No field specifications resolved for module {target!r}.")
        target_spec = dict(spec, fields=target_fields)
        report = validate_spec(target_spec, existing_source=existing_source, sugar_version=sugar_version)
        if report["summary"]["invalid_field_count"]:
            raise ValueError(f"Field validation failed for {target!r}; no packages were created.")
        stem = package_stem(prefix, target, version)
        archive = output_root / target / f"{stem}.zip"
        report_dir = output_root / target / "reports" / stem
        if archive.exists() or report_dir.exists():
            raise FileExistsError(f"Refusing to overwrite existing package version or reports: {archive}")
        resolved_beans[target] = candidate

    summaries = []
    for target in modules:
        target_spec = dict(spec, fields=[field for field in spec["fields"] if field["module"] == target])
        summaries.append(_build_package_from_spec(annexure, target_spec, target, version, output_root,
                                                  resolved_beans[target], existing_source, sugar_version, prefix))
    return summaries


def validate_zip(path: Path, module: str, version: str, package_id: str, files: dict[str, str],
                 fields: list[dict[str, Any]]) -> dict[str, Any]:
    errors: list[str] = []
    php_binary = shutil.which("php")
    php_syntax: dict[str, Any] = {"status": "not_run", "reason": "PHP CLI not found on PATH"}
    try:
        with zipfile.ZipFile(path, "r") as archive:
            bad_member = archive.testzip()
            if bad_member:
                errors.append(f"ZIP CRC failure in {bad_member}")
            names = set(archive.namelist())
            expected_names = {"manifest.php"} | {f"src/{relative}" for relative in files}
            if "manifest.php" not in names:
                errors.append("Missing root manifest.php")
            unexpected = sorted(names - expected_names)
            if unexpected:
                errors.append("Unexpected package members: " + ", ".join(unexpected))
            for relative in files:
                if f"src/{relative}" not in names:
                    errors.append(f"Missing package source file src/{relative}")
            manifest = archive.read("manifest.php").decode("utf-8") if "manifest.php" in names else ""
            if f"'version' => '{version}'" not in manifest:
                errors.append("Manifest version does not match requested version")
            if f"'id' => '{package_id}'" not in manifest:
                errors.append("Manifest ID is missing or incorrect")
            if "'is_uninstallable' => 'true'" not in manifest:
                errors.append("Manifest uninstallability flag is missing")
            if "'acceptable_sugar_versions'" not in manifest or "'regex_matches'" not in manifest:
                errors.append("Manifest Sugar version compatibility is missing")
            if "'copy' =>" not in manifest or "'language' =>" not in manifest:
                errors.append("Manifest install definitions are incomplete")
            if any(field["type"] in {"enum", "multienum"} for field in fields) and "'to_module' => 'application'" not in manifest:
                errors.append("Application-scope enum language is not registered to application")
            if f"'to_module' => '{module}'" not in manifest:
                errors.append(f"Module language is not registered to {module}")
            for field in fields:
                field_name = field["field_name"]
                vardef_path = f"src/custom/Extension/modules/{module}/Ext/Vardefs/{field_name}.php"
                vardef = archive.read(vardef_path).decode("utf-8", errors="replace") if vardef_path in names else ""
                if f"'fields'][{php_string(field_name)}]" not in vardef:
                    errors.append(f"Missing database field definition for {field_name}")
                if "'type' =>" not in vardef or f"'type' => {php_string(field['type'])}" not in vardef:
                    errors.append(f"Incorrect Sugar field type for {field_name}")
                if field["type"] in {"enum", "multienum", "parent"}:
                    list_name = enum_list_name(field_name)
                    app_path = next((f"src/{p}" for p in files if p.startswith("custom/Extension/application/Ext/Language/")), None)
                    app_language = archive.read(app_path).decode("utf-8", errors="replace") if app_path and app_path in names else ""
                    if f"'options' => {php_string(list_name)}" not in vardef:
                        errors.append(f"Missing dropdown-list reference for {field_name}")
                    if f"[{php_string(list_name)}]" not in app_language:
                        errors.append(f"Missing application-scope dropdown definition for {field_name}")
                    for option in field.get("options", []):
                        if php_string(option["value"]) not in app_language:
                            errors.append(f"Dropdown value {option['value']!r} is missing for {field_name}")
                module_language_path = next((f"src/{p}" for p in files if p.startswith(f"custom/Extension/modules/{module}/Ext/Language/")), None)
                module_language = archive.read(module_language_path).decode("utf-8", errors="replace") if module_language_path and module_language_path in names else ""
                if php_string(label_key(field_name)) not in module_language or php_string(field["label"]) not in module_language:
                    errors.append(f"Missing module language label for {field_name}")
                if any(field.get("layout_targets", {}).get(key, False) for key in ("create", "edit", "detail")):
                    view_file = f"custom/Extension/modules/{module}/Ext/Metadata/views/record_{field_name}.php"
                    view_content = archive.read(f"src/{view_file}").decode("utf-8", errors="replace") if f"src/{view_file}" in names else ""
                    if not view_content or php_string(field_name) not in view_content:
                        errors.append(f"Missing record layout metadata for {field_name}")
                if field.get("layout_targets", {}).get("list", False):
                    view_file = f"custom/Extension/modules/{module}/Ext/Metadata/views/list_{field_name}.php"
                    view_content = archive.read(f"src/{view_file}").decode("utf-8", errors="replace") if f"src/{view_file}" in names else ""
                    if not view_content or php_string(field_name) not in view_content:
                        errors.append(f"Missing list layout metadata for {field_name}")
            dependencies = [name for name in names if "/vendor/" in name or name.startswith("vendor/") or name.endswith("composer.json")]
            if dependencies:
                errors.append("Unexpected third-party dependency files included: " + ", ".join(sorted(dependencies)))
            if php_binary:
                lint_errors = []
                with tempfile.TemporaryDirectory(prefix="sugar_php_lint_") as temp:
                    for member in sorted(name for name in names if name.endswith(".php")):
                        lint_file = Path(temp) / (re.sub(r"[^A-Za-z0-9_.-]", "_", member))
                        lint_file.write_bytes(archive.read(member))
                        result = subprocess.run([php_binary, "-l", str(lint_file)], capture_output=True, text=True, check=False)
                        if result.returncode != 0:
                            lint_errors.append(f"{member}: {(result.stderr or result.stdout).strip()}")
                if lint_errors:
                    errors.extend("PHP lint failed: " + error for error in lint_errors)
                    php_syntax = {"status": "failed", "errors": lint_errors}
                else:
                    php_syntax = {"status": "passed", "files_checked": sum(name.endswith(".php") for name in names)}
    except (OSError, zipfile.BadZipFile, KeyError) as exc:
        errors.append(f"Unable to read generated ZIP: {exc}")
    return {
        "valid": not errors,
        "errors": errors,
        "zip_integrity": "passed" if not errors else "failed",
        "source_files": len(files),
        "manifest_structure": "passed" if not errors else "failed",
        "php_syntax": php_syntax,
        "target_runtime_installation": "not_verified",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("annexure", type=Path, help="Source XLSX annexure")
    parser.add_argument("--module", help="Exact target module; if omitted, build one package per identified module")
    parser.add_argument("--version", required=True, help="Package semantic version, e.g. 1.0.0")
    parser.add_argument("--output-root", type=Path, default=Path("packages"))
    parser.add_argument("--bean-name", help="Bean class for custom modules; standard modules are mapped automatically")
    parser.add_argument("--bean-map", type=Path, help="JSON object mapping exact module names to bean class names")
    parser.add_argument("--existing-source", type=Path, help="SugarCRM source root for existing-field checks")
    parser.add_argument("--sugar-version", help="Target SugarCRM version, if known")
    parser.add_argument("--prefix", default="BSE", help="Package naming prefix (default: BSE)")
    args = parser.parse_args()
    try:
        bean_map = json.loads(args.bean_map.read_text(encoding="utf-8")) if args.bean_map else None
        if bean_map is not None and not isinstance(bean_map, dict):
            raise ValueError("--bean-map must contain a JSON object of module names to bean class names.")
        summaries = build_packages(args.annexure, args.version, args.output_root, args.module, args.bean_name,
                                   bean_map, args.existing_source, args.sugar_version, args.prefix)
    except (ValueError, FileExistsError, RuntimeError) as exc:
        parser.exit(2, f"error: {exc}\n")
    print(json.dumps(summaries[0] if len(summaries) == 1 else summaries, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
