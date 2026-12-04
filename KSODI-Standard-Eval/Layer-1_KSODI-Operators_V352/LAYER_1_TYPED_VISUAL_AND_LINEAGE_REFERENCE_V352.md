# KSODI Layer 1 Typed Visual and Lineage Reference V3.52

- **Version role:** additive V3.52 explanatory reference for the unchanged
  V3.51 Layer-1 operator contracts.
- **Method boundary:** the views preserve typed applications, results and
  lineage; they introduce no formula, score, dashboard or TIE operand.

## 1. Purpose and boundary

This companion shows how a Layer 1 observation can remain understandable to a
human reader and reconstructible for a developer, researcher, governance
reviewer or auditor without turning the display into a new measurement.

It uses one synthetic two-cutoff case across three connected views:

1. an object and evidence passport;
2. a typed K/S/O/D/I view; and
3. a human-readable timeline paired with a developer-readable lineage graph.

The views explain preserved V3.51 operator applications through the additive
V3.52 object, record and lineage seam. They do not change a K, S, O, D or I
formula, create a composite score, implement a dashboard, activate a TIE
registry or introduce a V3.60 observation object.

The diagrams are reference projections. The attributable records, not the
graphics, remain the primary observation objects.

## 2. Shared synthetic case

The example contains one source-attributed message occurrence and one retained
carrier revision.

At the first evidence cutoff, the declared O application can inspect the
message segment but not the required reference segment. O is therefore
`not_observable`. K, S, D and I were not selected for that application bundle.

At a later cutoff, a protocol attachment is discovered in the retained
carrier. The later evidence supports the bounded statement that the attachment
was present in that retained carrier revision. It does not prove when the
attachment entered the carrier, that the first Observer detected it, that a
participant saw or used it, or that its eventual role was already resolved.

The later discovery may support a new reference-space decision and a new O
application. It does not rewrite the first cutoff or convert the original
`not_observable` result into a number.

### Stable example identities

| ID | Role in the example |
| --- | --- |
| `E01` | one-time source-attributed message occurrence |
| `C01@rev1` | retained carrier revision |
| `T01` | declared Layer 1 target event / observed-unit mapping |
| `S01` | message segment admitted as target evidence |
| `S02` | later-discovered protocol segment; not automatically a target, TIE or admitted reference member |
| `D01` | later discovery record for `S02` |
| `B01` | original concrete measurement-basis instance at cutoff `C1` |
| `B02` | later concrete basis candidate at cutoff `C2` |
| `G01` | original O Source-Need Gate record |
| `G02` | later O Source-Need Gate check or planned check |
| `APP01-O` | original O application |
| `APP02-O` | later O application, pending until actually executed |
| `RES01-O` | original typed O result record |
| `R02` | later assessment record; not automatically a numeric result |
| `VIEW01`, `VIEW02` | distinct display projections over distinct preserved records |

The identifiers are illustrative. They specify logical distinctions, not a
mandatory physical database schema.

## 3. View A — Object and evidence passport

The passport answers the question “What exactly is being observed under which
conditions?” before a reader interprets a score or visual mark.

| Field | Cutoff `C1` — original observation | Cutoff `C2` — later assessment |
| --- | --- | --- |
| Observation question | Is the target sufficiently grounded in the required declared reference space? | Can the newly discovered segment support a new declared reference-space assessment? |
| Target event | `T01` | `T01`; same target, new assessment |
| Native occurrence | `E01` | `E01` |
| Carrier revision | `C01@rev1` | `C01@rev1` |
| Admitted target evidence | `S01` | `S01` |
| Additional material | not detected/admitted at `C1` | `S02` discovered by `D01`; role and admission require separate decisions |
| Measurement basis | `B01` | `B02` candidate |
| Gate | `G01` | `G02` pending or separately executed |
| O application | `APP01-O` | `APP02-O` pending until execution |
| Result or assessment | `RES01-O = not_observable` | `R02 = assessment pending`; no invented numeric result |
| Evidence cutoff | `C1` | `C2` |
| Known limit | required reference segment was unavailable to the declared application | original entry time, participant receipt/use and earlier Observer detection remain unresolved |

The passport is not a universal object schema. A domain-specific profile may
need different native objects, carriers, evidence units or reference objects.
It must preserve the same logical separations and an attributable return path.

Accessibility reading: “The same target and retained carrier are inspected at
two evidence cutoffs. The later cutoff adds a discovery and a possible new
assessment without changing the original result.”

## 4. View B — Typed five-operator view

Layer 1 carries one separately typed result per selected operator application.
Only `numeric` carries a numeric value.

### 4.1 Shared visual grammar

| Suggested mark | Machine status or state | Reading |
| --- | --- | --- |
| `● 0.00` | `numeric` | valid numeric zero; not missingness or failure |
| `○ N/S` | `not_selected` | operator was not selected under the declared profile |
| `◇ N/O` | `not_observable` | required evidence or basis could not be inspected under the declared conditions |
| `⊘ N/A` | `not_applicable` | no valid operator-domain basis exists for the declared question |
| `! failure` | processing/configuration state | no valid Method result was emitted |
| `◐ incomplete` | technical workflow state | attempted route did not fully emit the required evidence/result object |
| `? unresolved` | resolution/review state | identity, role or admission remains unresolved |

Shape, label and text carry the meaning together. Colour may assist but must
not be the only status carrier. Numeric scales and categorical status marks
require separate legends.

### 4.2 Same target, two cutoffs

| Operator | Original cutoff `C1` | Later cutoff `C2` |
| --- | --- | --- |
| K | `○ N/S` | `○ N/S` |
| S | `○ N/S` | `○ N/S` |
| O | `◇ N/O` — `RES01-O` | `? pending` — new gate/application not yet completed |
| D | `○ N/S` | `○ N/S` |
| I | `○ N/S` | `○ N/S` |

This matrix is a selection and status view. It is not a complete numeric Z
vector and does not permit IK, R_0 or IK_rel calculation. A pending workflow
state is not a fifth Layer 1 Method status.

### 4.3 Five-lane single-target reading

```text
K  ○ N/S  ── not selected
S  ○ N/S  ── not selected
O  ◇ N/O  ── required reference basis unavailable at C1
D  ○ N/S  ── not selected
I  ○ N/S  ── not selected
```

A genuine numeric `0.00` would be shown as `● 0.00`; it must never use the
same mark as `N/S`, `N/O`, `N/A`, failure or unresolved state.

Accessibility reading: “Five separate lanes retain the status of each
operator. O is not observable at the first cutoff. The other four operators
were not selected. No missing value is displayed as zero.”

## 5. View C1 — “KSODI is not a time machine” timeline

```mermaid
flowchart LR
    E["E01: message occurrence"] --> C["C01@rev1: retained carrier"]
    C --> C1["Cutoff C1"]
    C1 --> S1["S01 detected and admitted"]
    C1 --> G1["G01: O Source-Need Gate"]
    G1 --> R1["RES01-O: not_observable"]
    C --> D1["D01 at cutoff C2: S02 discovered later"]
    D1 --> U["Role / admission / original-entry time partly unresolved"]
    U --> B2["B02: later basis candidate"]
    B2 --> A2["APP02-O: new application pending"]
    R1 -. "predecessor / reassessment reference" .-> A2
```

The dashed relation does not overwrite `RES01-O`. It records that the later
assessment refers to the earlier result. The graph does not claim that
discovery time equals occurrence time or that the attachment was previously
visible, admitted, read or used.

Accessibility reading: “A message occurrence leads to a retained carrier and
an original not-observable O result. A protocol segment is found later. The
later basis and application remain separate and refer back to the preserved
original result.”

## 6. View C2 — Native-to-view lineage

```mermaid
flowchart TD
    E["E01: occurrence"] -->|"retained trace"| C["C01@rev1: carrier"]
    C -->|"target resolution"| T["T01: declared target"]
    C -->|"original extraction"| S1["S01: target evidence"]
    C -->|"later inspection"| D["D01: discovery"]
    D --> S2["S02: protocol segment"]
    S1 --> B1["B01: original basis at C1"]
    S1 --> B2["B02: later basis candidate at C2"]
    S2 -->|"role resolution and admission required"| B2
    T --> A1["APP01-O"]
    T --> A2["APP02-O: pending"]
    B1 --> G1["G01: original gate"]
    B2 --> G2["G02: later gate check"]
    G1 --> A1
    G2 --> A2
    A1 --> R1["RES01-O: not_observable"]
    A2 --> R2["R02: no numeric result yet"]
    R1 -. "reassessment reference" .-> R2
    R1 --> V1["VIEW01"]
    R2 --> V2["VIEW02"]
```

Arrow labels describe declared representation, membership, processing or
lineage. They do not by themselves establish causality, participant receipt,
agency, semantic uptake or equal access.

Every displayed mark should permit the following reverse route where the
governed records exist:

```text
view mark
  -> typed result or explicitly pending/technical record
  -> operator application and gate
  -> target, profile and concrete basis instance
  -> admitted evidence and selection decisions
  -> exact instrument input and transformation route
  -> retained carrier revision and locator
  -> declared loss or unavailable evidence boundary
```

Accessibility reading: “Two distinct application branches connect the same
target and retained carrier to separate basis, gate, result and view records.
The later branch refers to but does not replace the first.”

## 7. Optional cutoff selector

A future interface may offer:

```text
Cutoff C1 | Cutoff C2 | Comparison
```

- `Cutoff C1` shows only the original record and evidence available at `C1`.
- `Cutoff C2` shows the later discovery, decisions and new assessment state at
  `C2`.
- `Comparison` shows both preserved records side by side.

The selector changes a view. It does not mutate a record, merge the evidence
bases or recover an earlier hidden state. Actual deployments require separate
access, retention and authorization rules.

## 8. Forward and reverse acceptance questions

For every selected Layer 1 visual, ask:

### Forward suitability

- Which customer, research or governance question is being addressed?
- Which target and evidence profile answer that question?
- Which operator applications were selected, and why?
- Which independent outcome could test whether the instrument is useful for
  that question?

### Reverse reconstruction

- Can every mark return to one exact result or declared workflow state?
- Can that record return to its application, basis, profile and evidence
  cutoff?
- Are transformations, display rounding, aggregation and known loss visible?
- Does the route stop explicitly where evidence was not retained or never
  available?

A fluent explanation, an attractive chart or a plausible reconstruction does
not replace these checks.

## 9. Deliberate exclusions from V3.52

This companion does not standardize:

- a dashboard, database or service topology;
- a radar chart as the Layer 1 baseline;
- a composite health, quality, truth, safety or alignment score;
- interpolation across missing, inapplicable or incompatible points;
- point clouds, 3-D surfaces or role-specific domain dashboards;
- a full TIE type system, Slice, Bridge, corridor or R-Family visual object;
- Controller, Actor or automated action authority;
- standardized shorthand for later object/evidence/instrument/reconstruction-
  space change dimensions. Where needed, V3.52 spells out these non-metric
  distinctions; final terminology and possible typing remain V3.60 research.

Those questions remain implementation choices, optional didactic forms or
separately governed V3.60 and Future Work.
