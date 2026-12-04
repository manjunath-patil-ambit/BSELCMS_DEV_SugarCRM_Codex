# Module workspaces

Create one child folder per approved SugarCRM module or delivery scope. A module folder contains the module's requirements, approvals and activity reports:

```text
<ModuleName>/
├── AGENTS.md                 # optional module-specific rules; cannot weaken root rules
├── README.md                 # module identity, approval, status and delivery notes
├── requirements/
│   └── requirements-matrix.md
└── reports/
    ├── implementation-report.md
    └── delivery-report.md
```

Store all package artifacts separately in the workspace-root `Packages/` directory. BSELCMS releases use `Packages/BSELCMS_<PackageName>_V<MAJOR>.<MINOR>.<PATCH>/` with `src/`, `reports/`, `pack.php`, `version`, and `releases/`. Annexure pipeline packages may use `Packages/<ExactModuleName>/` as documented in `docs/ANNEXURE_AUTOMATION.md`. Keep the source, builder, reports and ZIP together in their package folder. Preserve prior releases.
