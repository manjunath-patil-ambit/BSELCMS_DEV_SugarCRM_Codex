# Git workflow

This workspace may initially be outside a Git repository. Preserve any existing repository and local changes; do not initialize Git unless the owner asks.

## Branches
- Feature: `feature/<module-or-change>-<short-description>`
- Bug fix: `fix/<module-or-change>-<short-description>`
- Release preparation: `release/<package-id>-<version>`
- Keep names lowercase with hyphens; avoid personal data and environment secrets.

## Commits
Use concise conventional prefixes, for example:
- `feat(<module>): add approved custom module`
- `feat(<module>): add annexure-defined fields`
- `fix(<module>): correct approved validation`
- `docs(sugarcrm): document package deployment`
- `build(<module>): package version 1.0.1`

Commit only the approved, reviewed files for the change. Do not include annexures containing confidential data unless the repository owner explicitly directs and policy allows it. Do not commit secrets, credentials, Sugar core source, caches, generated logs or environment-specific config. Check `.gitignore` and `git status` before staging.

## Pull, push and merge
1. Confirm the intended remote and branch; inspect `git status` and current branch.
2. Fetch and review upstream changes before merging. Preserve local work; resolve conflicts deliberately and inspect the final diff.
3. Do not force-push, reset, clean, or discard work. Push only when requested and only to the intended remote/branch.
4. Use the team's pull request/review process. Summarize scope, package artifact/version, validation evidence, deployment notes and known limitations.
5. After merge, record the commit/tag associated with each environment deployment and the exact ZIP checksum.

## Deployment relationship
Git source and a Module Loader ZIP are related release artifacts. Keep the module source, package builder, version and delivery report together. Promote an immutable built ZIP across DEV/QA/UAT when feasible and record its checksum; do not silently rebuild or replace a published artifact.
