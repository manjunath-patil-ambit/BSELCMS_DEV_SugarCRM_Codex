# Requirements intake

Place source business requirements here. Keep originals unchanged; Codex analyzes them and writes normalized requirements and reports separately.

```text
requirements/
├── srs/
│   ├── incoming/       # original SRS documents (DOCX, PDF, XLSX, etc.)
│   └── analyzed/       # extracted requirement notes and traceability
├── annexures/
│   ├── incoming/       # original field/module annexures (XLSX, CSV, TSV)
│   └── analyzed/       # normalized tables/JSON; never replace the originals
├── reports/            # reusable setup or cross-module pre-implementation reports
└── README.md
```

For each request, tell Codex which SRS/annexure file(s) to use and the requested module or scope if known. If there are several files, identify the controlling version or ask Codex to compare them. Codex should record filenames, versions, relevant sheet/page/row references, and unresolved conflicts in the implementation report.

Do not place credentials, database dumps, production data, or unrelated confidential records here. Git tracking depends on the data classification and repository policy; review `.gitignore` before committing source documents.

The reusable new-module base package proposal is documented in `reports/new-module-base-package/preimplementation-report.md`; implementation waits for explicit approval of that scope.
