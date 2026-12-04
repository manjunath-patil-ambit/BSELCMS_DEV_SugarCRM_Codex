# SugarCRM Reference Manifest

This manifest is the authoritative index for sources used to make SugarCRM-specific implementation decisions. Record the exact version, location, access date and applicability before relying on a source. A link or local path alone does not mean its contents have been checked.

## Target environment

| Item | Target | Evidence/status |
|---|---|---|
| SugarCRM | 25.1.3 (Build 20) | User-provided target; confirm on each deployment |
| PHP | 8.4.27 | User-provided target; confirm against the deployed instance/runtime |
| MySQL Workbench | 8.4.10 | User-provided tooling version; database server version is not specified |
| IDE | Visual Studio Code | User-provided |
| Version control | Git | User-provided; repository initialization/status must be checked |

## Reference sources

| Ref ID | Source | Version/scope | Location or identifier | Verified on | Status / notes |
|---|---|---|---|---|---|
| REF-001 | SugarCRM Developer Guide | Must specifically cover 25.1.3 Build 20 | Add licensed documentation URL/path here | — | **Pending**: no version-specific guide was supplied or verified during workspace setup |
| REF-002 | SugarCRM target instance/core implementation | 25.1.3 Build 20 | Record approved non-secret local path or instance/build identifier here | — | **Pending**: inspect only through authorized access; do not add licensed core source to Git/package |
| REF-003 | PHP manual / runtime | PHP 8.4.27 | Record exact manual/runtime source here | — | **Pending**: verify available functions and syntax against target runtime |
| REF-004 | Workspace SugarCRM skills | Skill versions installed in this Codex environment | `C:\Users\manjunath\.codex\skills\sugar-*` | 2026-11-16 | **Available patterns, not release authority**; verify all target-specific behavior independently |
| REF-005 | Annexure / business requirements | Per activity | Record filename, sheet and checksum in module report | Per activity | **Activity-specific**; user-provided requirements, not platform documentation |
| REF-006 | Organization development/deployment standards | Current organizational standard | Record document name/version/location here | — | **Pending**: no organizational standard supplied |
| REF-007 | AI for Sugar Devs toolkit master reference | Cites Sugar Developer Guide 25.2 | `ai-for-sugar-devs-main/reference/master_reference.md` | 2026-11-16 | **Reviewed, version mismatch**: helpful pattern summary; not authoritative for target 25.1.3 unless individually verified |
| REF-008 | AI for Sugar Devs annexure automation scripts | Current supplied toolkit version | `ai-for-sugar-devs-main/scripts/{annexure_reader.py,field_validator.py,package_builder.py}` | 2026-11-16 | **Reviewed, execution/tests not run**; reader supports XLSX; builder targets custom fields/layouts and has broad default compatibility settings requiring review |
| REF-009 | AI for Sugar Devs BSELCMS environment note | User-supplied environment record | `ai-for-sugar-devs-main/reference/bselcms_environment.md` | 2026-11-16 | Matches supplied Sugar/PHP/Workbench versions; does not verify CLI, DB server or runtime behavior |
| REF-010 | AI for Sugar Devs templates, gotchas and package notes | Supplied toolkit version | `ai-for-sugar-devs-main/templates/`, `reference/installdefs_cheatsheet.md`, `reference/module_anatomy.md`, `reference/common_gotchas.md`, `skills/` | 2026-11-16 | **Reviewed selectively**; patterns require target-version verification; legacy instructions to skip approval are superseded by this workspace's `AGENTS.md` |
| REF-011 | Sugar Developer Guide 25.1 — Module Loader and Introduction to the Manifest | 25.1 guide; not Build 20 instance validation | `https://support.sugarai.com/documentation/sugar_developer/sugar_developer_guide_25.1/architecture/module_loader/`; `https://support.sugarai.com/documentation/sugar_developer/sugar_developer_guide_25.1/architecture/module_loader/introduction_to_the_manifest/` | 2026-12-04 | Official Sugar documentation consulted for general manifest keys and installdefs mapping; target instance/edition behavior remains unverified |

| REF-012 | User-supplied Sugar Module Builder package example | SugarCRM 25.1.3 / package `BSE_Base_BOA_Upload_1_0` v1.0 | `references/BSE_Base_BOA_Upload_1_0.zip` | 2026-12-04 | Inspected root manifest, `beans.path`, directory copy mapping, application language mapping, and vardefs; useful local comparator, not independent proof of FCCB installation success |

| REF-013 | Sugar Developer Guide — Models | 25.2 guide; general SugarObject/VardefManager behavior, not target Build 20 verification | `https://support.sugarai.com/documentation/sugar_developer/sugar_developer_guide_25.2/data_framework/models/` | 2026-12-04 | Describes `VardefManager::createVardef()` applying default/assignable/team-security templates; corroborating pattern only. Target-specific use is grounded in REF-012 user-supplied 25.1.3 Module Builder ZIP. |

## Source precedence
1. Approved, version-specific SugarCRM 25.1.3 documentation and behavior verified on a 25.1.3 Build 20 instance govern product compatibility.
2. Approved organization standards govern local naming, review and deployment choices where they do not conflict with SugarCRM requirements.
3. Approved annexure and explicit user decisions govern business behavior and scope.
4. Workspace skills and examples are implementation aids only; they are not authority for version-specific claims.
5. General knowledge is a proposal until verified. Record it as unverified and avoid treating it as guaranteed compatibility.

The toolkit's root `AGENTS.md` has a legacy no-review/atomic-generation contract for some workflows. In this workspace, the user's explicit approval requirement and root `AGENTS.md` take precedence; toolkit instructions must not bypass the report-and-approval gate.

## Per-activity reference record
For each report, list the Ref IDs actually consulted, exact page/file/section, source version, access/verification date, claim supported and any limitation. If a required source cannot be accessed, identify the resulting compatibility uncertainty before asking for implementation approval. Never fabricate a citation, quote, version compatibility statement, module loader rule or Sugar API behavior.

## Manifest maintenance
Update this file when a new authoritative source is introduced or a version changes. Preserve history in Git. Do not store credentials, licensed documents, or copyrighted source contents here; store only permitted source identifiers and concise applicability notes.
