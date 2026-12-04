# Generic SugarCRM Module Creation — Codex Instructions

## 1. Purpose

Use this reusable instruction file to create any new SugarCRM custom module and generate a separate installable SugarCRM Module Loader ZIP package.

For each execution, provide only:

```text
Module Name: <TECHNICAL_MODULE_NAME>
```

Example:

```text
Module Name: BOA_Basis_of_Allotment
```

Codex must derive the remaining module details from the repository, SugarCRM version, and established project conventions.

## 2. Inspect Existing Project

Before implementation:

1. Inspect repository structure.
2. Identify the SugarCRM version and edition.
3. Inspect existing custom modules and their architecture.
4. Identify module registration and Bean class conventions.
5. Inspect vardefs, metadata, language files and layouts.
6. Locate any existing installable base package.
7. Identify existing package-building scripts or frameworks.
8. Check Git status and existing changes.
9. Check whether the requested module already exists.

Do not assume module paths, Bean class names, table names, package IDs or manifest structures.

### Missing base package or builder fallback

The starter repository may not contain an existing installable base package or package builder.

If either is missing:

1. Report the missing component in the analysis/design report.
2. Inspect the available SugarCRM project files and existing customization patterns.
3. Identify the package structure and implementation requirements for the detected SugarCRM version.
4. Propose creating a package-local builder under the versioned package folder described below.
5. Explain the proposed builder structure and package-generation process.
6. Wait for explicit implementation approval before creating the builder or package source files.

After approval, create or adapt the builder inside the project only.

Do not create builders, package artifacts, or release ZIPs inside the skills/toolkit repository.

If SugarCRM version or package compatibility cannot be verified, stop and request clarification.

## 3. Resolve Module Identity

Use the supplied technical module name.

Derive and verify:

- Module display label.
- Singular display label.
- Database table name.
- Bean class and class file.
- Module registration.
- Package name and package ID.
- Package version.
- Module-specific directory structure.

Follow existing project naming conventions.

If any important detail cannot be verified, mark it Pending in the analysis report.

## 4. Module Creation Scope

Create a complete base SugarCRM custom module.

Required components, where applicable to the target SugarCRM version:

- Module registration.
- Bean class.
- Vardefs.
- Language files.
- List View.
- Record View.
- Edit View.
- Detail View.
- Search definitions.
- Module metadata.
- Navigation/menu registration.
- ACL/security configuration.
- Required configuration files.

### Field creation restrictions

- Do not read or process Excel annexures.
- Do not extract fields from requirement documents.
- Do not create business-specific custom fields.
- Do not invent business fields.
- Do not create relationships unless explicitly required for base module functionality.
- Preserve standard SugarCRM system fields.
- Keep the module ready for future customization.

## 5. Analysis and Approval

Before implementation, prepare an analysis/design report containing:

1. Module technical name.
2. Detected SugarCRM version and edition.
3. Proposed display and singular labels.
4. Database table name.
5. Bean class and verification source.
6. Existing module architecture.
7. Existing base package availability.
8. Existing package builder availability.
9. Proposed module components.
10. Package identity and version.
11. Proposed source and release locations.
12. Existing file conflicts.
13. Risks and pending clarifications.

### Approval rules

**Analysis/report stage:**

- Analysis and design reports are permitted before implementation approval.
- Reports must be saved under the reports directory.
- Analysis must not modify module source files, existing package files, shared configuration, or builder scripts.
- Do not create a package ZIP.

**Implementation stage:**

Wait for explicit user approval before:

- Creating module source files.
- Creating or modifying package builders.
- Creating package manifests.
- Modifying package-generation configuration.
- Generating the release ZIP.
- Modifying existing module or shared customization files.

If the user requests changes to the design, update the analysis report and obtain approval for the revised design.

## 6. Package Source and Release Separation

Use the existing repository's package-building framework if one is available and compatible.

If no builder exists, follow the approved fallback in Section 2 and create a project-local builder only after implementation approval.

Maintain one versioned package folder per package release:

```text
Packages/BSELCMS_<PACKAGE_NAME>_V<MAJOR>.<MINOR>.<PATCH>/
├── src/
├── reports/
├── pack.php
├── version
└── releases/
```

Example for package `BOA_Basis_of_Allotment`, version `1.0.0`:

```text
Packages/BSELCMS_BOA_Basis_of_Allotment_V1.0.0/
```

Maintain this structure inside that package folder:

**Package source:**

```text
Packages/BSELCMS_<PACKAGE_NAME>_V<VERSION>/src/
```

**Reports:**

```text
Packages/BSELCMS_<PACKAGE_NAME>_V<VERSION>/reports/
```

**Installable release ZIP:**

```text
Packages/BSELCMS_<PACKAGE_NAME>_V<VERSION>/releases/
```

Keep source files, reports, builder scripts and release ZIPs separate.

### Package naming conventions

Package ID and package name must follow:

```text
BSE_<MODULE_NAME>
```

Example:

```text
BSE_BOA_Basis_of_Allotment
```

The stable Sugar package identity must be used consistently in:

- Manifest `name`.
- `installdefs['id']`.
- Package metadata.

Keep the manifest package ID stable across versions. The versioned output folder and ZIP use the separate `BSELCMS_..._V<version>` artifact naming convention below.

For a new module, use semantic version `1.0.0`.

For subsequent releases, inspect existing release files and package metadata and increment the patch version.

Keep the manifest version as a semantic version string:

```php
'version' => '1.0.0',
```

Never cast the version to a number.

### Package folder and ZIP naming

Use the `BSELCMS_` prefix and include the package name and semantic version in both the package folder and ZIP filename:

```text
BSELCMS_<PACKAGE_NAME>_V<MAJOR>.<MINOR>.<PATCH>/
BSELCMS_<PACKAGE_NAME>_V<MAJOR>.<MINOR>.<PATCH>.zip
```

Example:

```text
Packages/BSELCMS_BOA_Basis_of_Allotment_V1.0.0/
Packages/BSELCMS_BOA_Basis_of_Allotment_V1.0.0/releases/BSELCMS_BOA_Basis_of_Allotment_V1.0.0.zip
```

**The final ZIP must be written only to:**

```text
Packages/BSELCMS_<PACKAGE_NAME>_V<VERSION>/releases/
```

Do not write ZIP files into the source, reports, builder, or skills/toolkit directories.

### Source and release rules

- Never put package source files in the releases folder.
- Never put the final ZIP in the src folder.
- Do not package the entire repository.
- Do not overwrite unrelated source files or release packages.
- Do not include credentials, logs, caches, or development-only files.

## 7. SugarCRM Package Manifest and File Mapping

Build the root `manifest.php` from an inspected, approved BSELCMS Module Loader reference archive and verify version-sensitive values against the target instance or authoritative target-version documentation. The workspace reference `ai-for-sugar-devs-main/reference/reference package/BSE_Base_LockInBreakUp2_1_0.zip` was inspected on 2026-11-16; its relevant pattern includes `built_in_version`, `acceptable_sugar_versions` as `[0 => '']`, ENT/ULT flavors, `readme` and `icon` as empty strings, author `Ambit Software`, key `BSE`, uninstallable `true`, and `remove_tables` set to `prompt`. Its module `name` and `installdefs['id']` include a version suffix. These are observed reference values, not proof of 25.1.3 Build 20 compatibility.

Do not require an icon or README asset when the inspected reference has empty manifest values and no such asset is supplied. If an icon is supplied for a package, inspect its installation mapping and assets and follow that validated convention. Do not copy unrelated module-specific icons from the reference package.

Maintain the organization's artifact naming convention separately from Sugar's package identity:

- Package folder and ZIP: `BSELCMS_<PACKAGE_NAME>_V<MAJOR>.<MINOR>.<PATCH>`.
- Match `manifest['name']` and `installdefs['id']` exactly, including a version suffix when that is the convention of the chosen inspected reference. Record the precise ID in the implementation report.
- Keep the manifest version a semantic-version string.
- Retain `published_date` in the existing builder's format.
- Record any difference from the inspected reference and its rationale; never infer flavor or compatibility acceptance from the user's environment alone.

The reference archive's Module Builder package uses directory-level module copy and separate bean/application-language entries. Follow the reference's observed mapping style for equivalent Module Builder exports. Use individual copy entries only where required by the selected package type/framework; do not impose Extension Framework file mappings on a Module Builder export.

### Copy mappings

For every file installed through `installdefs['copy']`, create one individual mapping entry.

Each mapping must include the complete source and destination paths.

Example:

```php
'copy' => [
    [
        'from' => '<basepath>/Files/custom/Extension/modules/<MODULE_NAME>/Ext/Vardefs/<file>.php',
        'to' => 'custom/Extension/modules/<MODULE_NAME>/Ext/Vardefs/<file>.php',
    ],
],
```

Rules:

1. One mapping entry per copy-mapped file.
2. Use complete relative source and destination paths.
3. Do not replace individual file mappings with directory-level mappings.
4. Ensure every mapped source file exists inside the ZIP.
5. Ensure the destination path matches the intended SugarCRM installation path.
6. Do not include absolute machine-specific paths.

### Other module components

Do not route every module component through the `copy` section.

Use the appropriate SugarCRM `installdefs` sections for the target version and component type.

For example, verify and use the applicable sections for:

- Beans.
- Modules.
- Relationships.
- Language files.
- Custom files.
- Other supported package components.

Follow the existing BSELCMS package conventions and official SugarCRM implementation requirements.

The description must be derived from the approved module purpose. Do not
add or remove manifest keys or silently alter the specified values.

## 8. Validation

Perform:

1. Module registration validation.
2. Bean class validation.
3. Database table naming validation.
4. Vardef validation.
5. Language file validation.
6. Metadata and layout validation.
7. PHP syntax validation.
8. Duplicate module definition checks.
9. Manifest validation.
10. File mapping validation.
11. ZIP integrity validation.
12. SugarCRM version compatibility checks.
13. Source and release folder separation checks.
14. Verification that unrelated modules remain unchanged.
15. Confirm every required manifest key and value matches the approved
    reference, and that `README.txt` and `icon_BSE.gif` are present at the
    ZIP root.
16. Compare the manifest and referenced assets against the existing
    BSELCMS reference package, or report that comparison as not performed
    if the reference package is unavailable.

### Git validation

Git review is conditional.

If Git metadata exists:

- Review the complete Git diff.
- Identify added, modified and deleted files.
- Check for unintended changes.
- Report the current branch and Git status.

If Git metadata is unavailable:

- Do not initialize a Git repository.
- Clearly report that Git diff validation could not be performed.
- Perform a file/folder-level change review instead.
- Report all generated and modified files.

Never claim a validation passed unless it was actually performed.

## 9. Reports

Generate the following reports:

1. Analysis/design report.
2. Module implementation report.
3. Generated file inventory.
4. Validation report.
5. Package generation report.

Save all reports under:

```text
Packages/BSELCMS_<PACKAGE_NAME>_V<VERSION>/reports/
```

No field creation summary or annexure clarification report is required.

Reports must clearly distinguish:

- Completed.
- Pending.
- Failed.
- Not performed.
- Requires manual action.

## 10. Git and Change Control

- Check whether Git metadata is available.
- If available, review the complete diff.
- If unavailable, perform a file/folder-level change review.
- Do not initialize Git automatically.
- Do not commit, push, merge, deploy, or install the package without explicit approval.
- Do not revert or overwrite pre-existing user changes.
- Do not modify unrelated modules.

## 11. Final Deliverables

After approved implementation, provide:

1. Complete module source code.
2. Final installable ZIP in the releases folder.
3. Analysis/design report.
4. Generated file inventory.
5. Bean class and module registration details.
6. PHP syntax validation results.
7. Manifest validation results.
8. Copy mapping validation results.
9. ZIP integrity and compatibility validation.
10. Package builder details, if newly created.
11. Installation instructions.
12. Git diff review, if available.
13. File-level change review if Git metadata is unavailable.
14. Pending issues and manual post-installation actions.

## 12. Mandatory Execution Workflow

Follow this sequence for every module.

### Phase 1 — Inspection

- Inspect repository.
- Detect SugarCRM version.
- Locate existing base package.
- Locate package builder.
- Inspect comparable modules.
- Check existing module conflicts.
- Check Git availability.

### Phase 2 — Analysis

- Resolve module identity.
- Prepare analysis/design report.
- Identify missing base package or builder.
- Document proposed fallback if required.
- Identify missing information and compatibility risks.
- Save the report before implementation approval.

### Phase 3 — Approval

Wait for explicit implementation approval.

No module source, builder, manifest, or release ZIP changes are allowed before approval.

### Phase 4 — Implementation

After approval:

- Create the base module.
- Reuse the existing package framework if available.
- Otherwise create a project-local package builder.
- Create package source files.
- Generate the manifest.
- Apply correct SugarCRM `installdefs` sections.
- Generate one complete-path copy mapping per copy-mapped file.
- Generate the installable ZIP only under `Packages/BSELCMS_<PACKAGE_NAME>_V<VERSION>/releases/`.

### Phase 5 — Validation

- Validate module components.
- Validate PHP syntax.
- Validate manifest and package identity.
- Validate all file mappings.
- Validate ZIP integrity.
- Verify release location.
- Review Git diff if available.
- Otherwise perform file-level change review.

### Phase 6 — Final Report

Provide:

- Module details.
- Source location.
- Exact ZIP location.
- Package ID and version.
- Builder information.
- Validation results.
- Installation instructions.
- Any outstanding issues.

## Expected Outcome

A reusable process that accepts only a SugarCRM technical module name and creates a complete base custom module with its own installable Module Loader ZIP package.

The workflow must support both existing SugarCRM projects with a configured package builder and new starter repositories without a base package or builder.

No annexure processing, no automatic business-field creation, no unrelated module modifications, and no release artifacts outside the designated releases directory.
