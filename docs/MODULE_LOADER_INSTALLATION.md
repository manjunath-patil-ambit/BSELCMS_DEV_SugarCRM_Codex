# SugarCRM Module Loader installation guide

This guide is a release checklist, not a substitute for the target instance's release-specific administrator/developer documentation. Confirm menu names, package compatibility, backup and upgrade behavior against the registered references and your operational runbook before use.

## Before installation
- Confirm the package was approved, built for the intended scope and reviewed. Record package filename, version and SHA-256.
- Confirm target environment (DEV, QA or UAT), Sugar version/build, edition/flavor, PHP version, locale and installed package history.
- Verify the manifest's acceptable versions/flavors against the actual target. Do not assume an example regex or flavor list is correct.
- The supplied annexure package builder currently has a broad default Sugar-version regex and flavor list. Confirm these values specifically for SugarCRM 25.1.3 Build 20 and the target edition before using its ZIP.
- Review archive contents and ensure no credentials, local configuration, unrelated files or core-file changes are included.
- Back up the database and application files using the environment's approved backup procedure. Confirm restore ownership and maintenance window where applicable.
- Check prerequisites, permissions, disk space, custom code compatibility, dependency order and rollback plan. Test in DEV before QA/UAT promotion.

## Install through Module Loader
1. Sign in with an authorized administrator account.
2. Open the Admin area and Module Loader. Exact UI labels can vary by version/edition; use the registered 25.1.3 reference.
3. Upload the approved ZIP and review the package identity, version and compatibility information.
4. Run preflight/validation if provided. Stop on warnings or errors that have not been assessed.
5. Install the package and capture the result/log. Do not interrupt an active installation.
6. Follow package-specific post-install steps, such as repair/rebuild, permissions, scheduler configuration, data migration or cache clearing, only when listed in the approved delivery report.

## Post-install validation
- Confirm the package is listed as installed with the expected version.
- Run the documented repair/rebuild operation when required by package contents or the target-version guide. Review logs for failed extensions or SQL errors.
- Clear application/browser caches only as directed by the target-version guidance and operational runbook.
- Verify module navigation, labels, fields, dropdown options, required behavior, relationships/subpanels, access controls, imports/exports, and expected workflows in the target environment.
- Review application and PHP logs. Check database schema and generated extension files through supported procedures; do not patch core files to resolve install issues.
- Record tester, timestamp, environment, package checksum, results, defects and sign-off.

## DEV → QA → UAT promotion
- Promote the same immutable ZIP and checksum through environments where configuration permits. Do not rebuild a different artifact under the same version without recording a new release.
- Reconfirm target version, edition, integrations, data dependencies, permissions and environment-specific settings at each stage.
- Capture install and smoke-test evidence separately for DEV, QA and UAT. Resolve defects and repeat approval/build/versioning as required.
- Production deployment is outside this guide unless separately approved and governed by the production change process.

## Failure, repair and rollback
- Capture exact error text, package checksum, installer logs and environment details before retrying.
- Use the target release's supported repair/rebuild and cache-clearing procedures; inspect logs afterward.
- Do not assume uninstall reverses database changes or migrated data. Review package uninstall behavior and restore plan before uninstalling.
- If installation leaves inconsistent state, stop repeated retries, follow the approved recovery runbook, and restore from backup if directed by the environment owner.

## Installation record
Record package/version/checksum, environment and Sugar build, install operator/time, preflight result, install result/log location, repair/cache actions, functional checks, defects and approval/sign-off.
