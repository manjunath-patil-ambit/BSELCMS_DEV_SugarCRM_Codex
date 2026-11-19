# Annexure reading and requirement analysis

## Intake
1. Preserve the supplied original in `requirements/annexures/incoming/`; record its filename, format, date received, and checksum if useful. For SRS documents, keep the original in `requirements/srs/incoming/` and analyze alongside the annexure.
2. Identify workbook sheets, CSV/TSV delimiter and encoding, header rows, merged headers, hidden content, formulas, notes, and repeated tables. Do not assume the first sheet or first row is the complete specification.
3. For `.xlsx`, the reviewed reader at `ai-for-sugar-devs-main/scripts/annexure_reader.py` may produce normalized JSON under the module requirements folder. For `.csv`/`.tsv`, use a suitable parser and document delimiter/encoding. Retain a normalized copy under `requirements/annexures/analyzed/` or module requirements. Never modify the original annexure during analysis.
4. If the file cannot be read or formulas cannot be evaluated, state that limitation and request a usable export only if it blocks accurate interpretation. The toolkit reader is not a replacement for reviewing the workbook and its warnings.

## Requirement extraction
For each module, identify and trace:
- Proposed module display name, singular/plural labels, API/bean name, package ID and rationale.
- Fields: source location, label, proposed API name, Sugar field type, length/precision/scale, default, required/unique/indexed/audited/searchable flags, visibility/editability, validation and help text.
- Dropdowns: field, stored keys, labels, ordering, default, translation language and scope.
- Relationships: both endpoint modules, cardinality, relationship name, role, deletion behavior, subpanel/list requirements and existing relationship checks.
- Other requirements: layouts, views, security, workflows, hooks, imports/exports, reports, integrations, migration/backfill, uninstall behavior and environment constraints.
- Cross-cutting constraints: Sugar edition, PHP, locale, timezone, deployment process and reference availability.

## Traceability matrix
Create `modules/<ModuleName>/requirements/requirements-matrix.md` with one row per requirement. Suggested columns:

| ID | Source sheet/row/cell | Requirement | Proposed Sugar implementation | Assumption or question | Report status |
|---|---|---|---|---|---|

Do not convert uncertain language into a silent implementation choice. Identify duplicates, invalid names, unsupported type requests, conflicting defaults, unclear relationship direction, missing dropdown keys, and omitted labels. Mark each as confirmed, proposed, unresolved, or out of scope.

## Pre-implementation report
Save the report before implementation. Include:
1. Annexure inventory and extraction method.
2. Scope and proposed module/package boundaries.
3. Summary and traceability matrix location.
4. Proposed module and field mappings, dropdown options and relationships.
5. Assumptions, unresolved questions, conflicts and decisions needed.
6. Reference manifest entries used, including their verification status.
7. Files planned for creation/change, with any existing-file collision.
8. Validation plan, deployment considerations and known risks.
9. Exact approval statement naming the scope and stating that no implementation starts until explicit approval.

## Completion
After approved implementation, append actual file mappings, validation performed, package artifact/version, installation notes, deviations from report and remaining checks. Keep the original annexure unchanged.
