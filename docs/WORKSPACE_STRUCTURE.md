# Workspace structure

```text
SugarCRM_AI/
├── AGENTS.md                         # project-wide Codex policy and approval gate
├── README.md
├── .gitignore
├── requirements/
│   ├── srs/incoming/                 # original SRS/source documents; preserve unchanged
│   ├── srs/analyzed/                 # extracted notes and traceability
│   ├── annexures/incoming/           # original field/module annexures; preserve unchanged
│   ├── annexures/analyzed/           # normalized tables/JSON
│   └── reports/                      # setup/cross-module implementation reports
├── docs/
│   ├── WORKSPACE_STRUCTURE.md
│   ├── DEVELOPMENT_STANDARDS.md
│   ├── ANNEXURE_ANALYSIS.md
│   ├── ANNEXURE_AUTOMATION.md
│   ├── APPROVAL_GATE.md
│   ├── MODULE_LOADER_INSTALLATION.md
│   ├── GIT_WORKFLOW.md
│   └── VALIDATION_CHECKLIST.md
├── modules/
│   └── <ModuleName>/                 # one folder per approved module/change set
│       ├── AGENTS.md                 # optional narrower module-specific instructions
│       ├── README.md                 # scope, approvals, status, build/install notes
│       ├── requirements/             # normalized requirements and traceability matrix
│       └── reports/                  # pre-implementation and delivery reports
├── Packages/
│   └── <PackageArtifact>/            # source, builder, reports, version, and release ZIP
├── ai-for-sugar-devs-main/            # supplied toolkit; skills, templates, refs, scripts
├── prompts/
│   ├── analyze-annexure.md
│   ├── create-module.md
│   └── add-fields.md
├── references/
│   └── REFERENCE_MANIFEST.md         # explicit source/version/status registry
└── workflows/
    └── module-delivery.md
```

`<ModuleName>` is a placeholder, not a required module name. A change touching multiple modules may use a descriptive delivery folder and maintain module-specific requirements within it. All package types store source, builders, reports, version files, and release ZIPs under workspace-root `Packages/`. BSELCMS packages use the versioned `Packages/BSELCMS_<PackageName>_V<MAJOR>.<MINOR>.<PATCH>/` layout; annexure pipeline output uses `--output-root Packages`. Module-specific requirements and activity reports remain under `modules/<ModuleName>/`. Preserve prior releases. Do not check licensed SugarCRM core source, credentials, or environment-specific secrets into this workspace.

## Instruction scope

`AGENTS.md` at the workspace root governs all work. A module folder may add its own `AGENTS.md` for approved conventions, but it cannot weaken the root approval, preservation, or reference-verification requirements. Personal Codex-wide instructions belong in the user's Codex configuration outside this repository; this workspace does not edit that global configuration.
