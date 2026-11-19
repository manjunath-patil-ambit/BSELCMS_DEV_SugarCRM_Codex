# Module workspaces

Create one child folder per approved SugarCRM module or delivery scope. A typical child folder contains:

```text
<ModuleName>/
├── AGENTS.md                 # optional module-specific rules; cannot weaken root rules
├── README.md                 # module identity, approval, status and delivery notes
├── requirements/
│   └── requirements-matrix.md
├── reports/
│   ├── implementation-report.md
│   └── delivery-report.md
├── src/                      # package source staged for the module
└── package/
    ├── pack.php              # package-specific builder
    ├── version
    └── releases/
```

Create these only for an actual approved request. Do not add sample Sugar module or field names here. Use unique, descriptive paths for reports and preserve prior releases.
