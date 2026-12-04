# Annexure automation toolkit

The supplied `ai-for-sugar-devs-main/` directory is a reusable Sugar development toolkit. It contains:

- `scripts/annexure_reader.py` — extracts `.xlsx` field requirements and worksheet/row provenance to normalized JSON.
- `scripts/field_validator.py` — checks normalized field specifications, duplicates, supported types and unresolved configuration; can compare against a supplied Sugar source root.
- `scripts/package_builder.py` — generates module-scoped custom-field Extension Framework files, an MLP ZIP, and version-scoped reports; refuses to overwrite an existing package/report version.
- `skills/`, `prompts/`, `templates/`, `reference/`, `examples/` — topic workflows, module/relationship scaffolds, packaging guidance, troubleshooting notes and examples.
- `requirements/python.txt` — declares `openpyxl` for workbook parsing.

When preparing an environment to parse XLSX files, install the declared dependency with `python -m pip install -r ai-for-sugar-devs-main/requirements/python.txt` in the chosen Python environment. This setup review did not install dependencies or execute the scripts.

Keep the supplied toolkit intact and treat it as the canonical source for those scripts, skills and templates. Do not copy a second divergent copy into this workspace. Changes to toolkit files are project changes and follow the approval and preservation rules.

## Safe workflow

1. Preserve the original annexure under `requirements/annexures/incoming/`; place related SRS documents under `requirements/srs/incoming/`. The reader accepts `.xlsx` only; it does not process CSV/TSV. For those formats, use a separate suitable parser and document delimiter, encoding and row provenance.
2. For `.xlsx`, write normalized JSON to the module requirements folder. This is analysis only:

   ```powershell
   python ai-for-sugar-devs-main/scripts/annexure_reader.py `
     requirements/annexures/incoming/<annexure>.xlsx `
     --output modules/<ModuleName>/requirements/normalized-fields.json
   ```

   Supply `--module <ExactSugarModuleName>` only when the target is explicit. Review any difference between the worksheet candidate and override.
3. Review all workbook sheets and reader warnings manually. Extraction is not proof of correct business interpretation. Complete the requirements matrix, resolve or report ambiguities, compare existing metadata where available, consult the reference manifest, and write the pre-implementation report.
4. Stop for explicit approval as required by `docs/APPROVAL_GATE.md`.
5. After approval, validate the normalized specification. The version is traceability input; it does not independently prove manifest compatibility.

   ```powershell
   python ai-for-sugar-devs-main/scripts/field_validator.py `
     modules/<ModuleName>/requirements/normalized-fields.json `
     --report modules/<ModuleName>/reports/field-validation.json `
     --sugar-version 25.1.3
   ```

6. Before invoking `package_builder.py`, confirm approval covers module mapping, bean class, package prefix/version, output path, fields and layout requirements. It writes ZIPs and reports, so never invoke it during analysis-only work. Inspect its CLI with `--help` when needed. Set `--output-root Packages` so annexure-generated packages are stored in the workspace-root package area. Supply an existing Sugar source/bean mapping when available; never guess a custom bean class.
7. Review the generated ZIP, manifest compatibility, field definitions, report counts and manual actions. The checks are static; the pipeline reports runtime installation as unverified. Follow `docs/VALIDATION_CHECKLIST.md` and the target-instance install guide.

## Scope and verification limits

- The scripts target annexure-driven custom fields and additive layouts. They are not a universal generator for full new modules, arbitrary relationships, hooks, REST endpoints, schedulers or custom field types. Use the relevant skill/template for those after approval.
- The reader supports `.xlsx`, not CSV/TSV.
- The builder has a broad default Sugar-version regex `(26|25|14)` and a fixed flavor list. This does not prove compatibility with SugarCRM 25.1.3 Build 20 or the installed edition. Verify or adjust manifest compatibility against registered 25.1.3 references before releasing; do not ship the default unreviewed.
- `--sugar-version` records version context but does not itself prove manifest compatibility. The builder can infer some standard bean names; custom module beans need explicit or source-verified mapping.
- The toolkit's `reference/master_reference.md` identifies its basis as the Sugar Developer Guide 25.2, while this workspace targets 25.1.3 Build 20. Treat toolkit notes and templates as implementation aids; verify version-sensitive claims against 25.1.3.
- `reference/bselcms_environment.md` matches the user-supplied Sugar/PHP/Workbench versions. It does not establish the database server version or whether PHP CLI is installed.
- The toolkit README describes an official Sugar Developer Guide directory that was not present in its `reference/` directory during this review.
- The toolkit includes tests, but they were not run during this documentation review.

## Useful references

See `references/REFERENCE_MANIFEST.md` for source precedence and verification status. Toolkit references include `reference/installdefs_cheatsheet.md`, `reference/module_anatomy.md`, `reference/common_gotchas.md`, and `reference/bselcms_environment.md`.
