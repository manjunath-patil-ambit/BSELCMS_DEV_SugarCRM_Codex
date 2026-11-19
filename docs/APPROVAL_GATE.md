# Approval gate

This workflow separates analysis from implementation. It applies to module creation, field changes, relationships, UI, integrations, package generation and other Sugar customizations.

## Stage A: analyze only
- Read the annexure and existing workspace/target-related files.
- Do not write or modify Sugar customization files, package files, manifests, generated code or release ZIPs.
- Write a reviewable implementation report and requirements matrix. Analysis artifacts may be written to the designated `reports/` and `requirements/` folders, without changing existing items unless authorized.
- List all planned files, target module names, field/relationship decisions, assumptions, unresolved questions, collisions and validation steps.

## Approval point
Stop after presenting the report and ask the user to explicitly approve the named scope. Accept approval only when it clearly refers to that report and authorizes implementation. Approval to analyze, general standing intent to use Codex, or approval for a different report is not approval for this implementation.

Example request:
> Please review `modules/<ModuleName>/reports/implementation-report.md`. Reply “Approve implementation of <named scope>” to authorize the listed changes and package build. Unresolved items listed in the report remain excluded until decided.

## Stage B: approved implementation
- Re-read the approved report and confirm the task is within its scope.
- Preserve existing files and changes. If a planned destination exists, stop before replacing it and request separate, explicit overwrite approval.
- Keep implementation limited to approved requirements. Material differences require a revised report and approval.
- Build and validate only approved package contents. Do not deploy to DEV/QA/UAT, commit, push or publish externally unless separately requested.

## Audit record
Record the approved report version/scope and approval date or conversation reference, implementation date, files changed, validations, package/version, and deviations in the module delivery report. Never infer approval from silence.
