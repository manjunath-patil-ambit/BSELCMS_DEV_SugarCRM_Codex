from __future__ import annotations

import json
import tempfile
import unittest
import zipfile
from pathlib import Path

from openpyxl import Workbook

from scripts.annexure_reader import read_annexure
from scripts.field_validator import validate_spec
from scripts.package_builder import build_package, build_packages, validate_semver


def make_annexure(path: Path) -> None:
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "BOA_Basis_of_Allotment"
    sheet.append([
        "Tab Name", "Panel Name", "Db Name", "Display Name", "Data Type", "Is Mandatory",
        "Is Read Only", "Audit", "Reportable", "Is Import Allowed", "Is Mass Update", "Merge", "Any Help Text",
    ])
    sheet.append([
        "BOA_Basis_of_Allotment", "Business Card", "designated_exchange_c", "Designated Exchange", "DropDown",
        "Yes", "No", "Yes", "Yes", "Yes", "No", "No", "NA",
    ])
    sheet.append([None] * 13)
    sheet.append([None] * 13)
    sheet.cell(5, 2, "Designated Exchange")
    sheet.cell(6, 2, "BSE")
    sheet.cell(7, 2, "NSE")
    workbook.save(path)


class AnnexureAutomationTests(unittest.TestCase):
    def test_reads_dropdown_block_and_explicit_module_override(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "boa.xlsx"
            make_annexure(source)
            spec = read_annexure(source, module_override="Accounts")
        self.assertEqual(spec["fields_total"], 1)
        field = spec["fields"][0]
        self.assertEqual(field["module"], "Accounts")
        self.assertEqual(field["source_module_candidate"], "BOA_Basis_of_Allotment")
        self.assertEqual(field["type"], "enum")
        self.assertEqual(field["options"], [{"value": "BSE", "label": "BSE"}, {"value": "NSE", "label": "NSE"}])
        self.assertEqual(field["panel"], "Business Card")
        self.assertEqual(field["layout_targets"], {"create": True, "edit": True, "detail": True, "list": True})

    def test_reads_merged_cells_aliases_and_more_than_200_fields(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "many.xlsx"
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Listing Fields"
            sheet.merge_cells("A1:K1")
            sheet["A1"] = "Module Field Dictionary"
            sheet.append(["Module Name", "Field API Name", "Field Label", "Field Type", "Required", "Audited", "Read Only", "Reportable", "Importable", "Mass Update", "Database Length"])
            for index in range(225):
                sheet.append(["li_Listing", f"custom_field_{index}_c", f"Custom {index}", "Varchar", "No", "Yes", "No", "Yes", "Yes", "No", 80])
            sheet.merge_cells(start_row=3, start_column=1, end_row=227, end_column=1)
            workbook.save(source)
            spec = read_annexure(source)
        self.assertEqual(spec["fields_total"], 225)
        self.assertEqual(spec["fields"][0]["module"], "li_Listing")
        self.assertEqual(spec["fields"][-1]["field_name"], "custom_field_224_c")
        self.assertEqual(spec["fields"][0]["length"], 80)

    def test_explicit_module_columns_are_not_overridden(self):
        with tempfile.TemporaryDirectory() as temp:
            source = Path(temp) / "multi_module.xlsx"
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Fields"
            sheet.append(["Module Name", "DB Name", "Display Name", "Data Type", "Is Mandatory", "Is Read Only", "Audit", "Reportable", "Is Import Allowed", "Is Mass Update"])
            sheet.append(["Accounts", "account_flag_c", "Account Flag", "Boolean", "No", "No", "Yes", "Yes", "Yes", "No"])
            sheet.append(["Contacts", "contact_flag_c", "Contact Flag", "Boolean", "No", "No", "Yes", "Yes", "Yes", "No"])
            workbook.save(source)
            spec = read_annexure(source, module_override="Accounts")
        self.assertEqual([f["module"] for f in spec["fields"]], ["Accounts", "Contacts"])
        self.assertEqual(spec["fields"][0]["module_source"], "module_column")

    def test_validator_reports_duplicates_unknown_flags_and_missing_options(self):
        invalid = {
            "source_file": "bad.xlsx",
            "fields": [
                {"module": "Accounts", "field_name": "BadName", "label": "Bad", "type": "enum", "options": [], "layout_targets": {}},
                {"module": "Accounts", "field_name": "BadName", "label": "Bad", "type": "enum", "options": [], "layout_targets": {}},
            ],
        }
        report = validate_spec(invalid)
        self.assertEqual(report["summary"]["duplicate_field_count"], 1)
        self.assertGreater(report["summary"]["invalid_field_count"], 0)

    def test_existing_field_scan_detects_a_defined_field(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            vardefs = root / "custom" / "Extension" / "modules" / "Accounts" / "Ext" / "Vardefs" / "test.php"
            vardefs.parent.mkdir(parents=True)
            vardefs.write_text("$dictionary['Account']['fields']['designated_exchange_c'] = [];", encoding="utf-8")
            make_annexure(Path(temp) / "boa.xlsx")
            spec = read_annexure(Path(temp) / "boa.xlsx", "Accounts")
            report = validate_spec(spec, existing_source=root)
        self.assertEqual(report["summary"]["invalid_field_count"], 1)
        self.assertIn("already appears", json.dumps(report["field_errors"]))

    def test_builds_module_scoped_zip_without_overwriting_versions(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            annexure = root / "boa.xlsx"
            make_annexure(annexure)
            summary = build_package(annexure, "Accounts", "1.0.0", root / "packages")
            archive = Path(summary["package_path"])
            self.assertEqual(archive.parent.name, "Accounts")
            self.assertTrue(summary["package_validation"]["valid"])
            self.assertTrue((Path(summary["reports_path"]) / "field_specification.json").is_file())
            next_version = build_package(annexure, "Accounts", "1.0.1", root / "packages")
            with zipfile.ZipFile(archive) as first_zip, zipfile.ZipFile(next_version["package_path"]) as next_zip:
                first_manifest = first_zip.read("manifest.php").decode("utf-8")
                next_manifest = next_zip.read("manifest.php").decode("utf-8")
                self.assertIn("'id' => 'BSE_Accounts'", first_manifest)
                self.assertIn("'id' => 'BSE_Accounts'", next_manifest)
                first_languages = {name for name in first_zip.namelist() if "Ext/Language" in name}
                next_languages = {name for name in next_zip.namelist() if "Ext/Language" in name}
                self.assertEqual(first_languages, next_languages)
            with self.assertRaises(FileExistsError):
                build_package(annexure, "Accounts", "1.0.0", root / "packages")

    def test_automatically_builds_separate_packages_for_multiple_modules(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            annexure = root / "multi.xlsx"
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Fields"
            sheet.append(["Module Name", "DB Name", "Display Name", "Data Type", "Is Mandatory", "Is Read Only", "Audit", "Reportable", "Is Import Allowed", "Is Mass Update"])
            sheet.append(["Accounts", "account_flag_c", "Account Flag", "Boolean", "No", "No", "Yes", "Yes", "Yes", "No"])
            sheet.append(["Contacts", "contact_flag_c", "Contact Flag", "Boolean", "No", "No", "Yes", "Yes", "Yes", "No"])
            workbook.save(annexure)
            summaries = build_packages(annexure, "1.0.0", root / "packages")
            self.assertEqual({item["module"] for item in summaries}, {"Accounts", "Contacts"})
            self.assertTrue((root / "packages" / "Accounts" / "BSE_Accounts_1_0_0.zip").is_file())
            self.assertTrue((root / "packages" / "Contacts" / "BSE_Contacts_1_0_0.zip").is_file())

    def test_custom_module_requires_explicit_or_detected_bean_class(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            annexure = root / "custom.xlsx"
            workbook = Workbook()
            sheet = workbook.active
            sheet.title = "Fields"
            sheet.append(["Module Name", "DB Name", "Display Name", "Data Type", "Is Mandatory", "Is Read Only", "Audit", "Reportable", "Is Import Allowed", "Is Mass Update"])
            sheet.append(["li_Listing", "listing_flag_c", "Listing Flag", "Boolean", "No", "No", "Yes", "Yes", "Yes", "No"])
            workbook.save(annexure)
            with self.assertRaisesRegex(ValueError, "Bean class"):
                build_packages(annexure, "1.0.0", root / "packages")
            summaries = build_packages(annexure, "1.0.0", root / "packages", bean_map={"li_Listing": "Listing"})
        self.assertEqual(summaries[0]["bean_class"], "Listing")

    def test_semver_rejects_path_separators(self):
        self.assertTrue(validate_semver("1.0.0"))
        self.assertTrue(validate_semver("1.0.0-rc.1+build.4"))
        self.assertFalse(validate_semver("../1.0.0"))
        self.assertFalse(validate_semver("1.0"))


if __name__ == "__main__":
    unittest.main()
