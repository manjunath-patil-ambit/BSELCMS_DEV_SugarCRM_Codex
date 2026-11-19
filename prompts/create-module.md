# Create an approved SugarCRM module

Read `AGENTS.md`, the relevant development and packaging docs, the explicit reference manifest, and the approved report at `<report path>`.

Approval reference/scope: `<approval reference and exact approved scope>`

Implement the approved module requirements only for SugarCRM 25.1.3 Build 20 / PHP 8.4.27. Use the annexure traceability matrix; do not hardcode sample module names or requirements. Before writing, inspect Git status and every destination. Preserve user work. If a destination exists, do not overwrite it; report the collision and request separate overwrite approval.

Use the appropriate SugarCRM topic skills and verify version-sensitive behavior against registered references. Create module source and package builder under `modules/<ModuleName>/`; create a self-contained Module Loader ZIP only from approved source. Check manifest compatibility, `installdefs` routing, paths, labels, relationships, package identity and version against authoritative references. Do not deploy, commit or push unless separately requested.

Update the delivery report with source-to-file mapping, approval scope, package artifact, validations actually run, install instructions and any unverified checks. Do not describe target-instance behavior as verified unless it was tested on the target release.
