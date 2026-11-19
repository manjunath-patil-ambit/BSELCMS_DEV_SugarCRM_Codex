# SugarCRM Codex Development Workspace

Reusable project instructions and delivery workflows for SugarCRM 25.1.3 Build 20 / PHP 8.4.27. Module names and requirements are supplied per activity; nothing in this workspace assumes a particular business module.

## Start a module request
1. Put source documents in `requirements/srs/incoming/` and annexures in `requirements/annexures/incoming/`, or provide their paths and state the intended scope.
2. Ask Codex to follow `prompts/analyze-annexure.md`.
3. Review the implementation report. Codex must stop before changing customization/package files.
4. Give explicit approval for the report's named scope. Then use `prompts/create-module.md` or `prompts/add-fields.md`.
5. Review generated files, validation report, package ZIP, and `docs/MODULE_LOADER_INSTALLATION.md` before deployment.

## Reviewed Sugar development toolkit
The supplied `ai-for-sugar-devs-main/` folder contains reusable Sugar skills, reference notes, templates, examples, and an XLSX annexure reader → validator → package builder. See `docs/ANNEXURE_AUTOMATION.md` for how to apply it here, its supported scope, and verification caveats. Keep its original files intact unless changes are approved.

## Where to put requirements
Use `requirements/srs/incoming/` for SRS/source documents and `requirements/annexures/incoming/` for field or module annexures. See [requirements/README.md](requirements/README.md). Keep the source files unchanged; Codex writes analysis artifacts into the corresponding `analyzed/` folders or the module's requirements/report area.

## Approval is a hard gate
Explicit approval must identify or clearly refer to the report and approve implementation. A request to analyze, a request to prepare a report, or approval of a different scope does not authorize implementation. Any scope change returns to reporting and approval. Do not overwrite existing customizations without separate explicit approval.

## Folder guide
See `docs/WORKSPACE_STRUCTURE.md` for the full layout. Version-sensitive implementation references and their status are tracked in `references/REFERENCE_MANIFEST.md`.

## Git status
This setup does not initialize Git automatically. If this directory is not already a repository, initialize it only when the owner requests that. See `docs/GIT_WORKFLOW.md`.
