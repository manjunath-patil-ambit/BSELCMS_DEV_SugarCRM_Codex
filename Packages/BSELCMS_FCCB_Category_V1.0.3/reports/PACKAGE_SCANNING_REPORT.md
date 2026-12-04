# FCCB_Category v1.0.3 package scan

**Scan date:** 2026-12-04
**Status:** WARNING — static package structure checked; PHP lint and target-instance installation were unavailable.

## Package

- Archive: `releases/BSELCMS_FCCB_Category_V1.0.3.zip`
- SHA-256: `EE37A019D2C7747E8C7BB98A0C4B69DB0A8C4A1261DF4E684E3D394AC4D2459D`
- Target declaration: SugarCRM 25.1.3; the DEV instance was not accessed during this package scan.

## Checks performed

- Verified the archive opens and contains 38 readable entries.
- Verified the root `manifest.php`, FCCB bean and vardefs, application language, base basic/default filters, base list/record views, mobile metadata, and `metadata/metafiles.php` are included.
- Verified the module copy mapping points to `SugarModules/modules/FCCB_Category`, the bean mapping points to `modules/FCCB_Category/FCCB_Category.php`, application language registration is present, and `image_dir` points to `<basepath>/icons`.
- Verified the four FCCB icon files are present under `icons/default/images/` and visually inspected the 32px FCCB icon.
- Confirmed v1.0.0–v1.0.2 source and release files were not changed for this release.
- Kept BOA-specific activity-card behavior and artwork out of the FCCB package.

## Pending validation

- **PHP lint:** Not run; `php.exe` is unavailable in the workspace environment. The package builder itself was not executed; the archive was created with PowerShell/.NET using the same source tree and install mappings. Run `php -l` on every PHP source and `pack.php` in an environment with PHP before production use.
- **Target installation/UI:** Not run; this task environment did not provide an authenticated DEV SugarCRM session. Install the ZIP through Module Loader, run Admin > Repair as appropriate, then check module icon, list view, predefined filters, quick search, record create/edit/detail actions, and mobile layouts.
- **Search service:** The previous v1.0.2 log reported an Elasticsearch index 404. This UI package does not address search-index provisioning; verify it separately in Admin > Search.

The WARNING status records incomplete validations and does not by itself indicate a package code defect.
