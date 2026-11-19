# Add approved fields to a SugarCRM module

Read the workspace `AGENTS.md`, `docs/DEVELOPMENT_STANDARDS.md`, `docs/VALIDATION_CHECKLIST.md`, `references/REFERENCE_MANIFEST.md`, and the approved report at `<report path>`.

Target module/API name: `<module>`
Approval reference/scope: `<approval reference and exact approved fields>`

Implement only approved fields and supporting labels/dropdowns/layout changes for SugarCRM 25.1.3 Build 20 / PHP 8.4.27. Trace every field to its annexure row. Check existing fields, vardefs, labels, dropdowns, layouts, relationships and package content first. Follow the `_c` custom field naming convention where applicable; flag conflicts instead of renaming or overwriting silently.

Use the relevant SugarCRM custom-field and view-editing skills. Keep changes in the Extension Framework, preserve existing customizations, and build the module-scoped Module Loader package only after verifying all destinations are safe to create. Report all validations actually run and remaining target-instance checks. No deploy, commit or push unless separately requested.
