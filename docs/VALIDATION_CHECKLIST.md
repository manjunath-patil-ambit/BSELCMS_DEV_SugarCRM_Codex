# Testing and validation checklist

Complete the relevant items and mark **pass**, **fail**, **not applicable**, or **not run**. Include evidence or explain why an item was not run. Do not imply a Sugar instance test occurred when only static review was possible.

## Before implementation
- [ ] Annexure original preserved and inventory recorded.
- [ ] All relevant sheets/tables, formulas, hidden/merged content and option lists reviewed.
- [ ] Requirement matrix maps each requirement to sheet/row/cell and proposed implementation.
- [ ] Ambiguities, naming collisions, unsupported types and relationship uncertainties recorded.
- [ ] Reference manifest reviewed; version-sensitive claims cite verified sources or are marked unverified.
- [ ] Implementation report completed and explicit approval recorded for exact scope.

## Source review
- [ ] Only approved requirements implemented; no core files modified.
- [ ] Existing customizations inspected and preserved; no unapproved overwrite.
- [ ] Module, bean, field, relationship and package names are consistent and collision-checked.
- [ ] Field types, lengths, precision, defaults, required/index/search flags, options and labels trace to approved requirements.
- [ ] Relationships, roles, subpanels, metadata and language scopes are internally consistent.
- [ ] Security, access control, input validation, output escaping and data handling reviewed where applicable.
- [ ] PHP syntax checked for all generated PHP files using PHP 8.4.27 or compatible verified tooling.
- [ ] No credentials, environment secrets, unrelated files or licensed core source included.

## Package review
- [ ] Package-specific builder and version are present; existing releases are not overwritten.
- [ ] ZIP opens and includes root `manifest.php`, expected files and no accidental workspace paths.
- [ ] `$manifest` identity, version, target compatibility and flavor values are verified against references and intended instance.
- [ ] `$installdefs` routing and destination paths are checked for beans, copy, relationships, vardefs, layoutdefs, sidecar, language and `image_dir` as applicable.
- [ ] Package file inventory matches the approved report; checksum recorded.
- [ ] Install/uninstall and upgrade behavior assessed; destructive/data-loss concerns identified.

## Instance validation (record environment and evidence)
- [ ] DEV install and repair/rebuild/cache steps complete; logs reviewed.
- [ ] DEV smoke tests cover module visibility, CRUD, fields, dropdowns, relationships, layouts, permissions and required business behavior.
- [ ] QA install uses intended artifact/checksum; regression and integration checks recorded.
- [ ] UAT install uses intended artifact/checksum; user acceptance/sign-off recorded.
- [ ] Rollback/restore procedure and package uninstall limitations reviewed.
- [ ] Any failed or unrun check and required follow-up is documented.
