# Excel annexures

Place source `.xlsx` field annexures in this directory. Keep source workbooks unchanged. The automation writes normalized JSON and reports under `packages/<ExactModuleName>/reports/<PackageVersion>/`.

The reader supports column aliases, multiple worksheets, merged headers/cells, blank rows, inline dropdown values, and option blocks below a field row. Use `--module` to explicitly override a worksheet/module candidate; the override is recorded and surfaced for review.
