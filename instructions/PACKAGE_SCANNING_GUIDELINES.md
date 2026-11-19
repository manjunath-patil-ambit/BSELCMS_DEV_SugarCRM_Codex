# SugarCRM Mandatory Package Scanning Guidelines

**Document:** `instructions/PACKAGE_SCANNING_GUIDELINES.md`  
**Applies to:** All current and future SugarCRM packages  
**Target environment:** SugarCRM 25.1.3 (Build 20), PHP 8.4.27, MySQL 8.4.10  
**Purpose:** Make package scanning a mandatory quality gate before every package release.

---

## 1. Mandatory rule

Codex MUST scan the generated package before recommending it for release or delivering it as release-ready.

This applies to:

- New custom modules.
- Annexure-based module and field packages.
- Field-only customization packages.
- Relationships and logic hooks.
- UI and API customizations.
- Combined customization packages.
- Fix packs and subsequent package versions.

Package generation and package scanning are separate operations. A successful ZIP creation does not mean that the package is valid or installable.

Do not claim a package is installation-ready unless the required scans have passed. Do not claim installation testing was completed unless the package was actually installed and tested in a target SugarCRM environment.

## 2. Approval and change-control rules

Follow the project's existing approval workflow.

Before implementation approval, Codex may inspect the repository and prepare reports, but MUST NOT modify source files, package builders, manifests, shared configuration, or release ZIPs.

After explicit implementation approval, Codex may implement the approved changes and run scans.

Do not install, deploy, commit, push, merge, or overwrite a previous release without the user's explicit approval.

Never overwrite pre-existing user changes. Do not modify unrelated modules or files.

## 2.1 BSELCMS package folder and reference conventions

For BSELCMS packages, use the approved versioned artifact layout:

```text
Packages/BSELCMS_<PackageName>_V<MAJOR>.<MINOR>.<PATCH>/
├── src/
├── reports/
├── releases/BSELCMS_<PackageName>_V<MAJOR>.<MINOR>.<PATCH>.zip
├── pack.php
└── version
```

Keep module source, reports, builder files, and release ZIPs in their designated locations. Preserve the existing capitalization and paths in the repository. Do not invent package IDs from this filesystem naming convention: the artifact prefix `BSELCMS_` and Sugar manifest identity are separate values.

When available, inspect the approved reference archive at `ai-for-sugar-devs-main/reference/reference package/BSE_Base_LockInBreakUp2_1_0.zip`. The inspected archive on 2026-11-16 showed a Module Builder style package with `built_in_version`, ENT/ULT flavors, author `Ambit Software`, key `BSE`, empty `readme`/`icon`, `is_uninstallable` true, `remove_tables` set to `prompt`, a version-suffixed manifest `name`/`installdefs['id']`, a module directory copy mapping, bean registration, and application-language registration. Treat these as observed conventions for comparison, not universal SugarCRM requirements or proof of compatibility. Recheck the actual reference archive and target version for future package types/releases. Do not require README/icon ZIP assets when the manifest values are empty; validate each referenced asset when one is specified.

Record the exact manifest name, ID, version, reference archive, differences, and rationale in the scanning report. Version/flavor acceptance must be verified against the target environment or authoritative target-version documentation; a reference archive or PHP lint alone does not establish compatibility.

## 3. Required scan sequence

Run the following checks for every package:

1. Source and package inventory.
2. Package folder and ZIP-root structure.
3. Manifest PHP syntax and required values.
4. `installdefs` component declarations.
5. Copy-mapping source and destination validation.
6. PHP syntax scan for all packaged PHP files.
7. SugarCRM version and PHP compatibility review.
8. Module, Bean, vardef, language, metadata, and relationship consistency.
9. Database/table/field consistency, where database access or schema evidence is available.
10. Required asset and dependency checks.
11. Sensitive-data and unwanted-file checks.
12. ZIP integrity and actual ZIP-content inspection.
13. Final risk assessment and scanning report.

If a check cannot be performed, record `NOT PERFORMED` and explain why. Never convert an unperformed check into `PASS`.

Classify the overall scan as `WARNING` when material checks such as PHP lint, target-instance installation, or compatibility verification could not be performed, even if all performed static checks passed. ZIP creation or archive integrity alone never qualifies for `PASS`.

## 4. Package structure validation

Inspect the source package and the final ZIP.

Verify:

- `manifest.php` is at the expected ZIP root.
- Every file referenced by the manifest exists at the expected path.
- `README.txt` and icon assets exist if referenced by the manifest.
- The ZIP has the expected root structure and is not accidentally nested inside an extra directory.
- All intended source files are included.
- No unrelated repository content is included.
- No duplicate or conflicting destination files exist.
- The source, reports, builder, and release ZIP locations follow the project's approved folder structure.
- The ZIP filename and package version match the approved release version.

Do not assume a particular package layout if the repository contains an established, compatible BSELCMS package convention. Inspect and follow the verified project convention.

## 5. Manifest and installation-definition validation

Validate `manifest.php` and all applicable `installdefs` sections.

Check:

- PHP syntax.
- Package `name` and installation `id` consistency.
- Semantic version string.
- SugarCRM compatibility declarations.
- Required manifest keys and project-specific values.
- Required assets referenced by the manifest.
- Correct component declarations for Beans, modules, relationships, language files, copy operations, and other supported components.
- Every declared source path exists inside the package.
- Every destination path is correct for the target SugarCRM installation.
- No machine-specific absolute paths are used.
- No duplicate or conflicting destination mappings exist.

For BSELCMS packages, compare against the approved reference package and existing project conventions when available. If the reference package cannot be accessed, record that comparison as `NOT PERFORMED`; do not claim it passed.

Do not silently change approved manifest values or compatibility settings. Report conflicts and request clarification.

## 6. PHP syntax scanning

Run PHP lint against every PHP file included in the package, using the available PHP executable.

Example for a source directory:

```bash
find package_source -type f -name "*.php" -print0 | xargs -0 -n1 php -l
```

Example for extracted ZIP contents:

```bash
find extracted_package -type f -name "*.php" -print0 | xargs -0 -n1 php -l
```

Requirements:

- Scan all packaged PHP files, not only newly generated files.
- Record the PHP executable version used.
- Report every file that fails.
- Fix errors and rerun the scan.
- If PHP is unavailable, record `NOT PERFORMED`.

PHP lint confirms syntax only. It does not prove SugarCRM runtime or Module Loader compatibility.

## 7. SugarCRM compatibility and component checks

For the current project, use the verified target environment:

- SugarCRM 25.1.3 (Build 20).
- PHP 8.4.27.
- MySQL 8.4.10.

Verify the package against the actual target version and existing project patterns. Check, where applicable:

- Module registration and module identity.
- Bean class and class-file references.
- Vardefs and extension files.
- Language labels.
- List, Record, Edit, Detail, and Search metadata.
- Layouts and UI metadata.
- Relationships and relationship definitions.
- Logic hooks and hook registration.
- API registrations and custom entry points.
- ACL and security configuration.
- Installation and uninstallation definitions.
- Dependencies on other customizations or packages.

Do not infer runtime compatibility from PHP lint alone. If a SugarCRM test instance is unavailable, state that installation/runtime validation was not performed.

## 8. Database and vardef consistency

Where database access or a current schema export is available, compare the package definitions with the target database.

Check:

- Main module table.
- Custom table (`_cstm`), where applicable.
- Field names and physical column names.
- Data types and lengths.
- Required/null settings and defaults, where applicable.
- Duplicate field definitions.
- Existing field conflicts.
- Relationship references and join-table expectations.
- Whether the package attempts to introduce unintended schema changes.

Do not execute database changes during scanning. Do not assume that a database export is current unless its source and date are known.

If database access or schema evidence is unavailable, record the limitation as `NOT PERFORMED`.

## 9. Dependency, security, and unwanted-file checks

Inspect the package for:

- Missing custom dependencies.
- References to files or modules not included in the package.
- Credentials, passwords, tokens, private keys, or connection details.
- Logs, cache files, temporary files, local environment files, and development-only artifacts.
- Unintended executable or unrelated files.
- Unexpected file permissions or symbolic links, where the platform permits inspection.

Do not expose secret values in the report. Identify the file and finding without copying the secret into the report.

## 10. ZIP integrity and actual-content scan

After creating the ZIP, inspect the ZIP itself. Do not rely only on scanning the source directory.

Example:

```bash
unzip -t package.zip
```

Also list and inspect its contents:

```bash
unzip -l package.zip
```

Verify:

- ZIP integrity test succeeds.
- Expected manifest is at the correct root.
- All manifest-referenced files are present.
- All intended files are included.
- No unexpected nested directory is present.
- No unwanted files or secrets are included.
- ZIP filename and version are correct.

If `unzip` is unavailable, use another installed ZIP utility and record which tool was used. If no ZIP inspection utility is available, record the check as `NOT PERFORMED`.

## 11. Findings and severity

Classify findings as:

- **Critical:** Likely to cause package installation failure, severe security exposure, or destructive/unintended changes.
- **High:** Major functional, compatibility, or installation risk.
- **Medium:** Significant issue requiring review but not confirmed to block installation.
- **Low:** Minor issue or maintainability concern.
- **Informational:** Observation with no identified release blocker.

Every finding must include:

- Finding ID.
- Severity.
- File/path or component.
- Description.
- Evidence or command output summary.
- Recommended corrective action.
- Status: Open, Fixed, Accepted, or Not Reproducible.

Do not mark a finding as fixed until the correction has been made and the relevant scan rerun.

## 12. Release gate

Use these release recommendations:

### PASS — Eligible for release approval

- All applicable mandatory checks were performed.
- No unresolved Critical or High findings remain.
- ZIP integrity passed.
- Manifest and file mappings passed.
- Required PHP syntax checks passed.
- Remaining limitations and warnings are clearly documented.

A PASS is a recommendation for user release approval; it is not proof of successful installation unless installation testing was also performed.

### FAIL — Not eligible for release

Use FAIL if any of the following applies:

- An unresolved Critical or High finding remains.
- Manifest syntax or required structure is invalid.
- A required source file or mapped file is missing.
- PHP syntax errors exist in packaged PHP files.
- ZIP integrity fails.
- The package structure is invalid or required components are absent.

### WARNING — Manual review required

Use WARNING when no known Critical or High blocker remains, but one or more material checks could not be completed or Medium/Low findings remain.

Clearly identify what was not tested and what manual verification is required. Do not describe a WARNING package as fully validated or installation-ready.

## 13. Mandatory scanning report

Generate this report for every package release:

`PACKAGE_SCANNING_REPORT.md`

Save it under the package's `reports/` directory.

The report must include:

1. Package name and stable package ID.
2. Package version.
3. Target SugarCRM and PHP versions.
4. Database version, if relevant.
5. Source folder and final ZIP path.
6. Scan date and tools/versions used.
7. Package structure result.
8. Manifest result.
9. Installation-definition result.
10. Copy-mapping result.
11. PHP syntax result.
12. SugarCRM compatibility result.
13. Module/Bean/vardef/metadata/relationship result.
14. Database consistency result, or reason not performed.
15. Dependency and security result.
16. ZIP integrity and content result.
17. Findings with severity and status.
18. Corrective actions and rescans.
19. Checks not performed and reasons.
20. Final PASS, FAIL, or WARNING recommendation.
21. Manual installation and runtime tests still required.
22. Exact final ZIP SHA-256 checksum, to bind the report to the scanned artifact.

Use only these check statuses:

- `PASS`
- `FAIL`
- `WARNING`
- `NOT PERFORMED`

## 14. Rescan after corrections

Whenever a package source file, manifest, mapping, or package-building script is changed:

1. Re-run all affected checks.
2. Rebuild the ZIP.
3. Scan the newly generated ZIP again.
4. Update the scanning report with the new results.
5. Confirm the report corresponds to the exact ZIP being delivered.

Do not deliver an earlier ZIP after making corrections to the source.

## 15. Required final delivery summary

For every package, report:

- Package name and version.
- Package ID.
- Source location.
- Exact release ZIP location.
- Scanning report location.
- PASS / FAIL / WARNING recommendation.
- Summary of checks performed.
- Open findings and manual actions.
- Whether installation testing was actually performed.
- Whether release approval is still required.

## 16. Mandatory Codex instruction

This scanning guideline is mandatory and applies to every current and future SugarCRM package workflow.

Codex MUST NOT skip package scanning because a package is small, a change is field-only, a previous package passed, or the ZIP was generated successfully.

If scanning cannot be completed, explicitly report the limitation and do not claim the package passed.

The final ZIP must be scanned after its last generation and must be the exact ZIP referenced in the scanning report.
