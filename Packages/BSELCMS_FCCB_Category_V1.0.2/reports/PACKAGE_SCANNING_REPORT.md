# Package Scanning Report — FCCB_Category v1.0.1

**Package / stable ID:** `BSE_FCCB_Category`
**Version:** `1.0.1`
**Target declaration:** SugarCRM 25.1.3 Build 20 (user-provided); PHP 8.4.27 (user-provided)
**Scan date:** 2026-12-04
**PHP CLI:** 8.0.30 (`C:\xampp\php\php.exe`)
**ZIP:** `Packages/BSELCMS_FCCB_Category_V1.0.1/releases/BSELCMS_FCCB_Category_V1.0.1.zip`
**SHA-256:** `79BEC8E0197A8FFCA3FCECEE78F67F28CF9F649D5C08845719C509F72A3529D8`

**Overall status: WARNING — no target-instance installation was performed.**

| Check | Status | Finding |
|---|---|---|
| Package file inventory | PASS | 24 module source files plus root manifest (25 archive entries). |
| Archive layout | PASS | `manifest.php` at root; module under `SugarModules/`; no wrapping `src/` directory in ZIP. |
| Bean path | PASS | `beans.path` points to `modules/FCCB_Category/FCCB_Category.php`, matching the bean copy destination and the user-supplied Module Builder reference. |
| Copy mappings | PASS | `SugarModules/modules/FCCB_Category` and application language source are present; no duplicate destinations. |
| PHP syntax | PASS | 24 source PHP files, `pack.php`, and generated root manifest linted using PHP 8.0.30. |
| Target PHP compatibility | WARNING | Target PHP 8.4.27 CLI unavailable; lint was run using PHP 8.0.30. |
| ZIP integrity | PASS | Archive opened and all 25 entries read successfully. |
| Target Sugar version and edition | WARNING | Manifest is limited to version 25.1.3. Edition/flavor is not confirmed. |
| Sugar runtime / install | NOT PERFORMED | No DEV Module Loader installation or post-install cache rebuild verification in this run. |
| Search service behavior | NOT PERFORMED | Elasticsearch/global-search service and index status were not tested. |
| Reference comparison | PASS | Bean installed path, module directory copy, and application language mapping align with the supplied reference structure. Reference package contents were not copied. |
| Sensitive or unrelated artifacts | PASS | Archive contains module sources and root manifest only; no Sugar core, credentials, database dumps, or logs. |

## Remaining validation

Install this immutable ZIP through Module Loader on the DEV SugarCRM 25.1.3 instance. Verify `FCCB_Category` class loading, vardef rebuild/cache completion, module registration, and record UI. Record the exact Module Loader result and any follow-up log. Do not treat this static scan as confirmation of target installation or Elasticsearch health.
