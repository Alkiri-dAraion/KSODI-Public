# KSODI Layer 2 Typed Visual and Lineage Reference V3.52

## 1. Purpose and boundary

This additive reference demonstrates how to display typed Z records without
turning non-numeric states into zero, display rounding into operands or a
status transition into numeric movement.

It is a documentation reference, not a dashboard specification, empirical
fixture or validated domain profile. The V3.51 Z Method remains authoritative.

## 2. Shared synthetic case

The case uses one source-local trajectory `TRAJ-A` with three distinct target
events and Z assembly records:

| Position | Target | Z record | State |
| --- | --- | --- | --- |
| `k1` | `T-Z-01` | `RZ-01` | complete numeric Z |
| `k2` | `T-Z-02` | `RZ-02` | complete numeric Z, comparable with `RZ-01` |
| `k3` | `T-Z-03` | `RZ-03` | valid typed Z record; O is `not_observable`, therefore not complete |

The complete vectors are:

```text
Z(k1) = (0.62, 0.70, 0.55, 0.80, 0.48)
Z(k2) = (0.72, 0.65, 0.70, 0.76, 0.58)

Delta Z(k2)
  = (+0.10, -0.05, +0.15, -0.04, +0.10)
```

For this declared complete five-dimensional difference:

```text
Drift_L1      = 0.44
Drift_L1_norm = 0.088
Drift_L2      = 0.215870331...
Drift_L2_norm = 0.096540147...
```

At `k3`, K, S, D and I are numeric while O is `not_observable`. `RZ-03` is a
valid typed record but no complete numeric `Z(k3)` or complete
`Delta Z(k3)` exists.

The numbers are illustrative. They do not establish thresholds, health,
quality, improvement or deterioration.

## 3. View A — Z identity and assembly passport

| Field | `RZ-01` | `RZ-02` | `RZ-03` |
| --- | --- | --- | --- |
| Source / trajectory | `A / TRAJ-A` | `A / TRAJ-A` | `A / TRAJ-A` |
| Target / position | `T-Z-01 / k1` | `T-Z-02 / k2` | `T-Z-03 / k3` |
| Coordinate result IDs | `K1,S1,O1,D1,I1` | `K2,S2,O2,D2,I2` | `K3,S3,O3,D3,I3` |
| `T_Z` | five `numeric` | five `numeric` | `numeric,numeric,not_observable,numeric,numeric` |
| `A_Z` | `1,1,1,1,1` | `1,1,1,1,1` | `1,1,0,1,1` |
| Identity gate | open | open | open |
| Complete gate | open | open | closed |
| Complete Z | present | present | not constructed |
| Predecessor relation | none | comparable `RZ-01` | status transition from `RZ-02`; no complete numeric comparison |

The passport answers “Which typed state of which target was assembled from
which records?” before a chart invites interpretation.

## 4. View B — Typed five-coordinate strip

Suggested shared grammar:

| Mark | State | Reading |
| --- | --- | --- |
| `● 0.70` | numeric | full-precision value exists; shown text may be rounded |
| `○ N/S` | not selected | coordinate was not selected |
| `◇ N/O` | not observable | required evidence/basis could not be inspected |
| `⊘ N/A` | not applicable | no valid operator-domain basis exists |
| `! failure` | processing/configuration state | no valid coordinate result exists; Z assembly fails |

Example:

```text
RZ-02                     RZ-03
K  ● 0.72                 K  ● 0.68
S  ● 0.65                 S  ● 0.67
O  ● 0.70                 O  ◇ N/O
D  ● 0.76                 D  ● 0.74
I  ● 0.58                 I  ● 0.61

complete Z                typed Z, not complete
```

Do not draw the `RZ-03` O coordinate at radius zero. A polygon connecting that
invented point would falsely create a five-dimensional numeric state.

## 5. View C — Complete numeric movement

```mermaid
flowchart LR
    R1["RZ-01<br/>complete"]
    R2["RZ-02<br/>complete"]
    DZ["DZ-02<br/>signed Delta Z"]
    N1["L1 norm<br/>0.088"]
    N2["L2 norm<br/>0.09654..."]
    R1 -->|"comparable"| R2
    R1 --> DZ
    R2 --> DZ
    DZ --> N1
    DZ --> N2
```

The normalized norms are derived Method results under named metrics and
dimension five. They are not display normalization and do not replace the
signed vector `Delta Z`.

Accessibility reading: “Two complete comparable Z records produce one signed
five-coordinate difference. L1 and L2 norms summarize its magnitude under
named metrics while the signed difference remains retained.”

## 6. View D — Numeric movement versus status transition

```mermaid
flowchart LR
    R2["RZ-02<br/>complete"]
    R3["RZ-03<br/>incomplete"]
    ST["DTZ-03<br/>O status changed"]
    X["Delta Z(k3)<br/>not applicable"]
    P["partial Z<br/>separate profile"]
    R2 --> ST
    R3 --> ST
    R2 --> X
    R3 --> X
    R3 -. "separate gate" .-> P
```

| Diagram node | Exact typed reading |
| --- | --- |
| `RZ-02` | O is numeric `0.70`; complete Z is present. |
| `RZ-03` | O is `not_observable`; complete Z is not constructed. |
| `DTZ-03` | O changes categorically from `numeric` to `not_observable`. |
| `Delta Z(k3)` | Complete numeric movement is `not_applicable`. |
| partial Z | An optional `Z^[K,S,D,I]` requires a separately declared fixed profile. |

The status transition is categorical. It does not claim that O moved from
`0.70` to zero. The optional partial projection is a separately identified
diagnostic and cannot repair complete Z or canonical IK.

Accessibility reading: “O becomes unobservable at the third position. The
typed transition remains visible, complete numeric movement stops, and any
four-coordinate projection requires its own declared profile.”

## 7. View E — Native-to-display reverse lineage

```mermaid
flowchart TD
    C["carrier / occurrence"]
    T["target event"]
    A["operator applications"]
    R["typed operator results"]
    ZA["ZA-02<br/>Z assembly"]
    ZR["RZ-02<br/>typed Z record"]
    ZV["complete Z(k2)<br/>full precision"]
    DV["DZ-02<br/>named norms"]
    VP["VIEW-Z-02<br/>display"]
    C --> T
    T --> A
    A --> R
    R --> ZA
    ZA --> ZR
    ZR --> ZV
    ZV --> DV
    ZR --> VP
    DV --> VP
```

Every displayed mark should permit the reverse route:

```text
view mark
  -> display identity, selection, scale and rounding
  -> exact Z, Delta, norm, transition or partial record
  -> Z assembly and ordered coordinate-result IDs
  -> five operator applications, profiles and concrete bases
  -> admitted evidence, transformations and full-precision results
  -> target, retained carrier and known loss boundary
```

The route stops explicitly where raw material was not retained or evidence
was unavailable. A later explanation does not reconstruct discarded bytes or
retroactively create earlier observability.

## 8. Machine-rich and human-readable views

The machine object should retain full precision and typed identities. A human
view may show rounded values such as `0.10`, but must expose drill-down to the
stored value and policy.

For governance and non-technical readers, a compact view may show:

- complete / typed-not-complete / assembly-error;
- coordinate status symbols plus text;
- the signed direction of valid numeric movement;
- the declared metric and dimension;
- coverage, exclusions and a return-to-evidence action.

For developers and auditors, the drill-down additionally exposes IDs,
profiles, basis instances, full-precision operands, transformations,
compatibility decisions and provenance.

## 9. Forward and reverse acceptance questions

### Forward suitability

- Which question requires complete Z, a typed incomplete record, a partial
  diagnostic, numeric movement or only a status transition?
- Are all five coordinate applications aligned to one target and cutoff?
- Is the selected metric, dimension, window or partial set declared before
  interpreting the output?
- Which independent outcome could test the usefulness of this instrument for
  the declared question?

### Reverse reconstruction

- Can every mark return to one exact Z or derived record?
- Can that record return to its assembly and five coordinate results?
- Can each coordinate return to its application, basis, profile and evidence?
- Are full precision, mathematical normalization, display rounding and known
  loss distinguishable?

## 10. Deliberate exclusions from V3.52

This reference does not standardize:

- a radar chart, dashboard, database or API;
- zero filling, imputation or event-wise active-set renormalization;
- a universal health, quality, truth or alignment score;
- thresholds for acceptable movement;
- comparison across different partial masks or norm dimensions;
- inference of antecedent, correction, uptake, causal mechanism or
  intervention response from equal coordinates or temporal adjacency;
- a point-cloud, corridor, Slice, Bridge, Macro-TIE or R-family visual object;
- IK, R_0, IK_rel or Controller execution.

Those questions remain implementation choices, later-layer contracts or
separately governed Future Work.
