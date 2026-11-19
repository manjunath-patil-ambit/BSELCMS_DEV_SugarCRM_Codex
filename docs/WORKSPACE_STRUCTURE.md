# Workspace structure

```text
SugarCRM_AI/
├── AGENTS.md                         # project-wide Codex policy and approval gate
├── README.md
├── .gitignore
├── requirements/
│   ├── README.md
│   ├── srs/
│   │   ├── incoming/                 # original SRS/source documents; preserve unchanged
│   │   └── analyzed/                 # extracted notes and traceability
│   └── annexures/
│       ├── incoming/                 # original field/module annexures; preserve unchanged
│       └── analyzed/                 # normalized tables/JSON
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
│       ├── reports/                  # pre-implementation report and delivery report
│       ├── src/                      # staged Sugar package source tree
│       └── package/                  # package-specific builder/source for full-module work
├── packages/
│   └── <ExactModuleName>/            # annexure pipeline ZIPs and reports
│       └── reports/<PackageStem>/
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

`<ModuleName>` is a placeholder, not a required module name. A change touching multiple modules may use a descriptive delivery folder and maintain module-specific requirements within it. The annexure pipeline writes module-scoped ZIPs and reports under `packages/`; other package styles may keep their builder and source under the module folder. Preserve prior releases. Do not check licensed SugarCRM core source, credentials, or environment-specific secrets into this workspace.

## Instruction scope
`AGENTS.md` at the workspace root governs all work. A module folder may add its own `AGENTS.md` for approved conventions, but it cannot weaken the root approval, preservation, or reference-verification requirements. Personal Codex-wide instructions belong in the user's Codex configuration outside this repository; this workspace does not edit that global configuration.
