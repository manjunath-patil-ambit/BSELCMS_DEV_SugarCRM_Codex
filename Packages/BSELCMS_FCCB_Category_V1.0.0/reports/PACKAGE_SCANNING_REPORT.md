# Package Scanning Report — FCCB_Category

**Package name:** BSE_FCCB_Category  
**Stable package ID:** BSE_FCCB_Category  
**Version:** 1.0.0  
**Target:** SugarCRM 25.1.3 Build 20 (user-provided); PHP 8.4.27 (user-provided); database version not confirmed  
**Scan date:** 2026-12-04  
**Tools:** PowerShell 7 / .NET System.IO.Compression; PHP CLI 8.0.30 (`C:\xampp\php\php.exe`)  
**Source folder:** Packages/BSELCMS_FCCB_Category_V1.0.0/src/  
**Final ZIP:** Packages/BSELCMS_FCCB_Category_V1.0.0/releases/BSELCMS_FCCB_Category_V1.0.0.zip  
**SHA-256:** 6BF9D284EDF9BE4EDD2327E6786B64577170F2B0A8FE91AB4E94E2FB2C029057

**Overall recommendation:** **WARNING — Manual review required**

## Scan results

| Check | Status | Result |
|---|---|---|
| Package inventory | PASS | 24 source files plus root manifest (25 ZIP entries). |
| ZIP root/layout | PASS | manifest.php is at ZIP root; entries use forward-slash relative paths; no extra wrapper directory. |
| Manifest keys/identity | PASS | Static review confirms BSE_FCCB_Category, semantic version 1.0.0, MLP type, target declaration 25.1.3, and matching installdefs ID. PHP syntax was linted using CLI 8.0.30. |
| Installation definitions | PASS | Bean registration, individual copy entries, sidecar layout, legacy subpanel layout, and application/module language entries included. |
| Source mapping | PASS | Each <basepath> path referenced by installdefs exists in the archive; no duplicate copy destinations. |
| PHP syntax | PASS | `php -l` passed for 24 source files, `pack.php`, and the exact ZIP root manifest using PHP 8.0.30. |
| PHP target-runtime compatibility | WARNING | Syntax passed on PHP 8.0.30; the declared target PHP 8.4.27 CLI was unavailable. |
| Sugar version/edition compatibility | WARNING | Sugar Developer Guide 25.1 manifest documentation was consulted (REF-011); exact deployed edition is unknown and target installation was not tested. |
| Module/Bean/vardef/language/metadata consistency | WARNING | Static naming and source-path checks performed; Sugar runtime loading not tested. |
| Database/table consistency | NOT PERFORMED | No database or schema export available. |
| Dependencies/unwanted files | PASS | Archive has only module PHP sources and manifest; no environment, log, or SQL files detected. |
| ZIP integrity/content | PASS | .NET opened the ZIP, enumerated and read all entries, and verified root manifest and mapped sources. |
| Target installation test | NOT PERFORMED | No SugarCRM web instance was identified or accessible; no target URL/session was supplied. No local web server was listening on ports 80/443/8080. |
| Reference package comparison | NOT PERFORMED | The named BSE reference ZIP was not present in the workspace reference tree. |
| Package folder convention | PASS | Artifact is stored under workspace-root `Packages/BSELCMS_FCCB_Category_V1.0.0/`, consistent with workspace guidance. |

## Findings

- **Medium — Target PHP runtime differs from lint runtime.** `php -l` passed for 26 PHP files using PHP 8.0.30; rerun with PHP 8.4.27 before target installation. The package builder itself was linted but not executed.
- **Medium — Product edition not confirmed.** The manifest lists PRO, ENT, and ULT identifiers documented by Sugar. Confirm the intended deployed flavor's acceptance.
- **Medium — No installation/runtime validation.** A target SugarCRM instance was not accessible or identified. Provide the target URL or an accessible local instance, then install in a non-production SugarCRM 25.1.3 Build 20 environment and verify module registration, create/list/search flows, Quick Repair and Rebuild, and uninstall/table handling.
- **Low — Module icons absent.** No icon assets were supplied or generated; verify sidebar presentation on the target instance.

## Corrective actions / rescan

The initial archive attempt used Windows path separators and failed the content scan. It was replaced with the current ZIP using normalized forward-slash paths. The replacement ZIP was rescanned; all archive, source mapping, duplicate destination, and unwanted-file checks above passed. This report checksum identifies the replacement ZIP.

## Manual actions remaining

Repeat php -l under PHP 8.4.27; confirm target edition; provide access to a non-production SugarCRM 25.1.3 Build 20 instance and install/validate the package; verify the generated `fccb_categories` table and UI behavior. Do not describe the package as fully validated until those checks pass.











