# Package Scanning Report — FCCB_Category v1.0.2

**Package / stable ID:** `BSE_FCCB_Category`
**Version:** `1.0.2`
**Target declaration:** SugarCRM 25.1.3 Build 20 (user-provided); PHP 8.4.27 (user-provided)
**Scan date:** 2026-12-04
**PHP CLI:** 8.0.30 (`C:\xampp\php\php.exe`)
**ZIP:** `Packages/BSELCMS_FCCB_Category_V1.0.2/releases/BSELCMS_FCCB_Category_V1.0.2.zip`
**SHA-256:** `161C28898D8AB33A2C35BA7909ECACFC429D09196D0B8196F30FC9A248961808`

**Overall status: WARNING — module installation is user-confirmed; search index status remains unresolved.**

| Check | Status | Finding |
|---|---|---|
| Package inventory | PASS | 24 module source files plus root manifest (25 archive entries). |
| ZIP layout | PASS | Root `manifest.php`; module under `SugarModules/`, no wrapper directory. |
| Bean registration | PASS | `beans.path` matches installed bean destination. |
| Module copy/language | PASS | Module directory and application language sources are present. |
| PHP syntax | PASS | 24 source files, builder, and root manifest linted with PHP 8.0.30. |
| Vardef template call | PASS (static) | `VardefManager::createVardef()` uses `basic`, `team_security`, `assignable`. |
| Archive integrity | PASS | All 25 entries opened/read successfully. |
| Target installation | PASS (user-reported) | User reports v1.0.2 installed; screenshot shows FCCB Category listed in Studio. |
| Elasticsearch index | WARNING | Target log shows HTTP 404 for `…_fccb_category`; successful index creation/rebuild is not confirmed. |
| Target PHP compatibility | WARNING | PHP 8.4.27 CLI unavailable; static lint used PHP 8.0.30. |
| Sensitive/unrelated contents | PASS | No database dumps, credentials, Sugar core, or target logs included. |

## Search follow-up

Sugar's 25.1 administration guide says to schedule a system index after enabling a module for full-text search. In Admin > Search, enable FCCB_Category if needed, schedule its index, and confirm the Elasticsearch Queue Scheduler runs. The attached log and this static package scan do not verify completion of that task.
