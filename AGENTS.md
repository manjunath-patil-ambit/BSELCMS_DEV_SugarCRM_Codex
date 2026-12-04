# Codex Instructions: SugarCRM Development Workspace

## Scope and target
- This repository is a reusable SugarCRM development workspace for SugarCRM 25.1.3 Build 20, PHP 8.4.27, VS Code, and Git.
- Treat this file as the project-wide master instruction set. Follow applicable `AGENTS.md` files in deeper folders as well.
- Do not assume module names, field requirements, labels, dropdown values, relationships, package IDs, editions, or deployment URLs. Derive them from approved requirements and ask for clarification when material facts are missing.
- Treat `references/REFERENCE_MANIFEST.md` as the source registry. Version-sensitive claims must be tied to a listed, applicable reference. If none is available, mark the item unverified and do not invent a SugarCRM-specific fact.

## Mandatory approval gate
1. Read and inventory the annexure and related requirements without modifying application/customization files.
2. Produce a written implementation report under the relevant module's `reports/` folder (or in the user-designated location). Include interpreted requirements, traceability to source rows/sheets, assumptions, ambiguities, proposed Sugar files, package contents, target compatibility, validation plan, and risks.
3. Stop and request explicit approval for the described scope. No implementation, generated customization, package build, or overwrite is allowed until approval is received.
4. Approval is limited to the stated report and scope. A material change requires an updated report and renewed approval.
5. After approval, implement only approved items. Preserve existing customizations; inspect before writing and never overwrite an existing file or package without separate explicit approval.
6. Record approval scope/date (or conversation reference) and implementation outcome in the module activity report. If approval is not clear, ask; silence is not approval.

## Annexure handling
- Accepted inputs may include SRS documents and `.xlsx`, `.xls`, `.csv`, and `.tsv` annexures. Preserve SRS originals under `requirements/srs/incoming/` and annexures under `requirements/annexures/incoming/`; write extracted/normalized data under the matching `analyzed/` folder or module requirements folder.
- Inspect every relevant sheet, header, hidden row/column where accessible, merged-cell context, formulas, notes, and enumerated values. Do not silently discard content. For CSV, retain encoding and delimiter assumptions in the report.
- Build a traceable requirements matrix: source file/sheet/row or cell range; module; field/API name; label; Sugar field type; length/precision/default; required/unique/index/searchable/audited flags; dropdown key and options; relationship endpoints/cardinality/roles; visibility and layout; validation; and unresolved questions.
- Keep business labels separate from API names. Mark inferred values as proposals, never facts. Flag unsupported or contradictory requirements for resolution before approval.
- Use the spreadsheet skill when directly analyzing or editing spreadsheet artifacts; do not alter the source annexure unless asked.
- The supplied `ai-for-sugar-devs-main/` toolkit includes an XLSX reader, field validator, and module-scoped custom-field package builder. Consult `docs/ANNEXURE_AUTOMATION.md` before using it. Its reader currently accepts `.xlsx` only; CSV/TSV require a separate transparent parsing step and the same traceability and approval gate.
- The toolkit builder writes ZIPs and reports. Running it is implementation/package generation, so do not invoke it before explicit approval, even if it performs validation.

## SugarCRM implementation standards
- Use SugarCRM's Extension Framework and Module Loader conventions; do not modify core files.
- Select the relevant Sugar-specific topic skill for new modules, fields, relationships, hooks, REST APIs, schedulers, UI changes, notes attachments, icons, or package building. The feature-generator skill is an orchestrator, not proof that a generated artifact matches the target release.
- Verify every version-sensitive pattern against references registered in the reference manifest and, where available, the actual target instance/source. Do not copy the skills' sample version regex, edition list, author, or paths blindly into a production manifest.
- For outbound HTTP from SugarCRM PHP, follow the `sugar-external-resource-client` skill; do not use raw cURL/streams for HTTP.
- Use `<field_api_name>_c` for simple custom fields per this workspace's field convention. Confirm supported field type/options in the reference sources before implementation.
- Store all package artifacts under workspace-root `Packages/<PackageArtifact>/`, including source, package-local builder, reports, version, and release ZIP. Keep module requirements and activity reports under `modules/<ModuleName>/`. For the annexure toolkit, pass `--output-root Packages` so package output follows this same convention. Each package owns its builder and release output. Include only approved files and the appropriate Module Loader `manifest.php` / `installdefs` entries. This root `Packages/` rule overrides lower-case `packages/` output paths in supplied toolkit guidance; leave the toolkit intact and pass an explicit output root.
- For annexure-driven custom-field packages, use the reviewed toolkit pipeline and output layout documented in `docs/ANNEXURE_AUTOMATION.md` when its supported scope matches. For full modules and other feature types, use the appropriate Sugar skill/template and store their package artifacts under the workspace-root `Packages/` directory; keep requirements and activity reports module-scoped.
- Never claim a ZIP is production-ready solely because it was created. Report the checks performed and any unverified target-instance behavior.

## Git and preservation
- Start with `git status`, inspect the diff, and identify existing/untracked user work before changes.
- Do not reset, clean, force-push, rebase shared history, or discard user changes. Do not modify unrelated files.
- Use the branch and commit conventions in `docs/GIT_WORKFLOW.md`. Do not create a Git repository if this workspace is not one unless asked.
- Do not commit or push unless explicitly requested. Never include secrets, environment credentials, database dumps, or licensed SugarCRM source in packages or Git.

## Completion report
Summarize files changed, approved scope, implementation and package locations, validation actually run, unresolved verification items, and installation steps. Do not say tests passed unless they were run and passed. Do not run tests unless requested; static checks needed to substantiate package correctness are validation, not optional product tests.
