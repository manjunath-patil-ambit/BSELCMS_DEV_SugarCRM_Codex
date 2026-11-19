# Reusable module delivery workflow

1. **Intake:** receive annexure and scope; preserve the original; inspect repository status and references.
2. **Analyze:** follow `prompts/analyze-annexure.md`; map every requirement to a source location; identify ambiguity and existing-file collisions.
3. **Report:** save an implementation report and requirements matrix; list planned files, package boundaries and validation plan.
4. **Approval:** stop and obtain explicit approval for the report's exact scope. Revise and re-approve if material scope changes.
5. **Implement:** use applicable SugarCRM topic skills and verified references; work within `modules/<ModuleName>/`; do not overwrite existing customizations.
6. **Build:** run that package's own builder; confirm archive contents and manifest/installdefs. Do not replace existing release artifacts without explicit approval.
7. **Validate:** follow `docs/VALIDATION_CHECKLIST.md`; distinguish static checks from actual Sugar instance installation checks.
8. **Deliver:** provide ZIP path, version, checksum if available, file inventory, install/rollback notes, environment matrix and validation status.
9. **Git/deployment:** follow `docs/GIT_WORKFLOW.md` and the installation guide. Commit, push or deploy only when requested.
