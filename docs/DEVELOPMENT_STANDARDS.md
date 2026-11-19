# SugarCRM development standards

## Target and evidence
- Target: SugarCRM 25.1.3 Build 20 and PHP 8.4.27, unless an approved module report names another target.
- The explicit reference registry is `references/REFERENCE_MANIFEST.md`. Confirm version-specific APIs, file formats, manifest schema, module metadata and compatibility against sources registered there.
- Distinguish verified facts from assumptions. If licensed documentation or a target installation is unavailable, mark the item unverified and identify how it must be checked before release.

## Architecture and compatibility
- Use supported SugarCRM extension points and Module Loader conventions; do not edit core product files.
- Use applicable SugarCRM topic guidance for module creation, fields, relationships, UI, hooks, REST, scheduler jobs, icons, language registration and package generation.
- Treat any skill examples as patterns to verify, not target-release authority. In particular, verify exact Sugar versions/flavors, package metadata, bean registration, relationship metadata, field types and paths.
- Avoid adding dependencies or PHP language features unless they are supported by the declared target runtime and approved design.
- Follow SugarCRM's security and data-access APIs. Validate and authorize input, escape output in the relevant context, and avoid logging credentials or personal data.
- All outbound HTTP from PHP must follow the `sugar-external-resource-client` skill and target-release references.

## Names, fields and labels
- Derive module and field API names from approved annexure requirements. Never hardcode sample names from a prompt or skill.
- Simple custom field API names use the `_c` suffix under this workspace convention. Do not alter existing field names or introduce duplicates; inspect the target module metadata and report collisions.
- Map annexure terminology to supported Sugar field types and record conversions, precision, lengths, defaults, required status, indexes, dropdown storage keys/options and label translations in the requirements matrix.
- Keep user-facing labels distinct from API identifiers. Use language files and the appropriate module or application language scope.

## Packaging
- Package source is module-scoped. Each independently installable package has its own builder, manifest generation, version and release ZIP.
- Ensure the archive contains a valid root `manifest.php` with `$manifest` and `$installdefs`; route each source file to the correct installer section (beans, copy, relationships, vardefs, layoutdefs, sidecar, language, and `image_dir` where applicable).
- Build only after approval. Refuse to replace an existing release ZIP unless the user explicitly approves replacement. Include a package inventory and hash in the delivery report when practical.
- Do not call a package production-ready until static validation and install/upgrade behavior appropriate to the delivery have been addressed; state clearly what was and was not exercised on a Sugar instance.

## PHP and code quality
- Follow SugarCRM's supported PHP version and coding conventions. Use explicit types and return types where compatible with project conventions; avoid dynamic properties and unsafe input handling.
- Use strict comparisons and safe array access. Prefer immutable date handling where appropriate and supported.
- Keep PHP configuration and generated files deterministic. Do not embed environment-specific hostnames, credentials, or secrets.

## Change hygiene
- Inspect existing files and Git status before editing. Make the smallest approved change and preserve unrelated work.
- Record requirements-to-file traceability and implementation decisions. Do not claim validation that was not performed.
