# Layer 3 IK-Gesamtbild and Projection-Loss Reference V3.52

## 1. Purpose

This reference makes selected limits of the unchanged V3.51 IK calculations
visible. It uses exact cases from the published V3.51 mathematical reference
package and adds no new Method result.

The purpose is not to find one visually pleasing “best IK number”. It is to
show what each projection preserves, what it loses and how a reader can return
from a compact view to complete labelled Z, profiles and evidence.

`IK-Gesamtbild` deliberately remains the controlled German human-facing term.
The technical identifier is `ik_joint_evaluation_view`. English phrases such
as “overall picture”, “composite view” and “joint evaluation view” each convey
part of its function, but none is treated as an exact replacement for the
revisable, jointly navigable picture with a return route to its distinguishable
basis.

This document is the evidence and interpretation basis for the selected
four-part V3.52 Layer-3 content-and-layout reference. Its tables and compact
Mermaid diagrams expose required relations and GitHub rendering constraints.
They are not a prescribed dashboard or a polished graphical or HTML asset.

## 2. The joint view

```mermaid
flowchart LR
    Z["complete Z"] --> W["IK_w"]
    Z --> M["IK_M2"]
    Z --> R["IK_ref"]
    Z --> A["AxisDev_ref"]
    W --> V["IK-Gesamtbild"]
    M --> V
    R --> V
    A --> V
```

| Element | Exact reading |
| --- | --- |
| `IK_w` | Primary: active weighted projection. |
| `IK_M2` | Primary: normalized magnitude of complete Z. |
| `AxisDev_ref` | Primary: deviation from the fixed reference diagonal. |
| `IK_ref` | Derived support coordinate on that fixed diagonal; not independent confirmation. |
| `IK-Gesamtbild` | Navigable view over retained results; not a new calculation or total score. |

The short Mermaid labels protect GitHub rendering. The table carries the exact
meaning and remains part of the visual contract.

## 3. Static projection collision

Phase C fixes equal `IK_M2` while changing reference-axis position and shape:

| Case | Complete `Z=(K,S,O,D,I)` | `IK_ref` | `IK_M2` | `AxisDev_ref` |
| --- | --- | ---: | ---: | ---: |
| `C01` | `(0.5,0.5,0.5,0.5,0.5)` | `0.5` | `0.5` | `0` |
| `C02` | `(1,0.5,0,0,0)` | `0.3` | `0.5` | `0.4` |

```mermaid
flowchart LR
    C1["C01"] --> M["IK_M2 = 0.5"]
    C2["C02"] --> M
    C1 --> R1["ref 0.5 / dev 0"]
    C2 --> R2["ref 0.3 / dev 0.4"]
```

Equal magnitude does not establish equal axial position or equal complete Z.
Conversely, the Phase-B/D families show that equal reference-axis position can
hide different magnitude and shape.

Even the scalar bundle may collide. Under the equal profile, permutations of
one complete Z retain the same `IK_w`, `IK_M2`, `IK_ref` and `AxisDev_ref`
while changing operator identity. The bundle narrows the loss; it does not
recover labelled Z.

## 4. Same scalar history, different operator path

Phase F contains two out-and-back trajectories. One moves K and I; the other
moves S and O. They have identical histories for:

```text
IK_ref
IK_M2
AxisDev_ref
step magnitude
path length
net displacement
norm of ordinal Delta2 Z
```

Their complete labelled states and signed coordinate movements differ.

```mermaid
flowchart LR
    B1["balanced start"] --> KI["K/I excursion"] --> E1["same end"]
    B2["balanced start"] --> SO["S/O excursion"] --> E2["same end"]
```

| Retained level | K/I trajectory | S/O trajectory |
| --- | --- | --- |
| scalar history | identical | identical |
| path length | `0.565685424949` | `0.565685424949` |
| net displacement | `0` | `0` |
| labelled movement | K/I coordinates | S/O coordinates |

An endpoint-only or scalar-only view cannot reconstruct which operators moved.

## 5. Same endpoints, different path

Phase F also compares a direct contraction with a detour between the exact
same start and end:

| Trajectory | Net displacement | Path length | L2 norm of ordinal `Delta2 Z` |
| --- | ---: | ---: | ---: |
| direct contraction | `0.141421356237` | `0.141421356237` | `0` |
| detour | `0.141421356237` | `0.282842712475` | `0.244948974278` |

```mermaid
flowchart LR
    S["same start"] --> D["direct"] --> E["same end"]
    S --> T["detour"] --> E
```

The two trajectories have the same endpoints, net `Delta Z` and net scalar
changes. The detour is twice as long and changes direction. Equal outcome does
not establish equal route or absence of intermediate excursion.

## 6. Equal movement size, different response

Phase E applies equal-size signed perturbations to balanced and concentrated
starting states. Every perturbation has:

```text
||Delta Z||_2 = 0.1
```

Yet `Delta IK_M2` and `Delta AxisDev_ref` differ with signed direction and
starting Z. A zero `Delta IK_ref` can accompany increasing or decreasing
concentration.

```text
same movement size
  != same direction
  != same start-state relation
  != same IK response
```

The view therefore retains start Z, signed `Delta Z`, target Z, profile and
the full-precision component changes. No sign is intrinsically good, bad,
coherent or erroneous.

## 7. Profile sensitivity is not state movement

Phase G holds the complete state fixed:

```text
Z = (0.8,0.6,0.4,0.2,0.1)
IK_M2 = sqrt(0.242)
published reference = 0.491934955050
```

Only the declared weighting profile changes:

| Profile | `IK_w` |
| --- | ---: |
| equal | `0.42` |
| gradient | `0.51` |
| reversed gradient | `0.33` |
| K-peak | `0.61` |
| I-peak | `0.26` |

```mermaid
flowchart LR
    Z["same Z"] --> P1["equal: 0.42"]
    Z --> P2["K-peak: 0.61"]
    Z --> P3["I-peak: 0.26"]
```

No state movement occurred. The difference belongs to the selected projection
question. A visual must therefore show both Z identity and profile identity.
Learned or adaptive profiles require versioning and a separate state-versus-
profile-change analysis before any trajectory or alert claim.

## 8. Full precision versus display

```mermaid
flowchart LR
    Z["exact Z"] --> APP["IK application"]
    APP --> RAW["full precision"]
    RAW --> VIEW["display view"]
```

| Stage | Example | May become later Method operand? |
| --- | --- | --- |
| complete Z | exact labelled coordinates | yes, where the Method permits |
| mathematical result | exact: `sqrt(0.242)`; published reference: `0.491934955050` | yes, under its exact result identity |
| rounded display | `0.49` | no |
| mapped display | `49/100`, colour or screen position | no |

Mathematical normalization and display normalization are separate operations.
The display records scale, clipping, rounding, selection and known loss.

## 9. Native-to-view reverse route

```mermaid
flowchart TD
    C["carrier"] --> T["target"]
    T --> O["operator results"]
    O --> Z["typed Z"]
    Z --> A["IK application"]
    A --> R["IK results"]
    R --> V["joint view"]
    V --> D["display"]
```

Every displayed mark should permit the reverse route:

```text
display mark and display policy
  -> joint view and exact component-result IDs
  -> IK application, formulas, profile and full precision
  -> exact Z revision and ordered coordinate-result IDs
  -> operator applications, bases and admitted evidence
  -> target, retained carrier and known loss boundary
```

The route stops explicitly where material was unavailable, not retained or
transformed with declared loss. A later explanation does not recreate missing
historical evidence.

## 10. Audience-relative projection

A human or governance view may lead with:

- the selected question and target;
- the three primary readings plus the derived `IK_ref` locator;
- “same visible result, different retained state/path/profile” warnings;
- full-precision drill-down and a return-to-evidence action.

A developer or auditor additionally needs:

- application, result, Z and profile IDs;
- full-precision operands and formulas;
- typed eligibility and compatibility decisions;
- window/trajectory membership, exclusions and order;
- display transformation and provenance.

Both views project the same governed records. The simpler view is not a
different result and the technical view is not automatically the better view
for every question.

## 11. Forward and reverse acceptance questions

### Forward suitability

- Which IK reading answers the declared question?
- Is complete Z eligible and is the selected profile fixed before comparison?
- Does the visual preserve the collision, path or profile distinction relevant
  to the question?
- Which independent outcome could test the usefulness of the selected reading?

### Reverse reconstruction

- Can every mark return to one exact result and Z revision?
- Are the three primary readings distinguishable from derived `IK_ref`?
- Can equal projected outputs return to all distinguishable source states?
- Are full precision, mathematical normalization and display mapping separate?
- Are ordered paths and profile changes retained rather than inferred later?

## 12. Deliberate exclusions from V3.52

This reference does not standardize:

- a dashboard, radar chart, database or API;
- empirical weights, thresholds, corridors or alerts;
- a universal quality, truth, health or alignment score;
- a richer IK projection or a merged “best” scalar;
- Pace, causal mechanism, participant memory or hidden state;
- an `R_0`, `IK_rel` or R-family result;
- Controller action or intervention.

Those questions remain implementation choices, empirical research or later
versioned contracts.

## 13. Selected content-and-layout reference

The selected V3.52 Layer-3 content-and-layout reference combines, over one
declared synthetic evidence bundle:

```text
IK-Gesamtbild readings
  + static projection collision
  + ordered path comparison
  + same-state/different-profile comparison
  + reverse route to complete Z and evidence
```

The human/governance surface may be approachable and narrative. The
developer/auditor surface may expose more identities, operands and precision.
Both remain projections of the same records. The four-part content and panel
order are selected; the polished graphical or HTML implementation remains
open.

## 14. Exact evidence anchors

- [Typed record matrix and retention reference](./LAYER_3_TYPED_RECORD_MATRIX_AND_RETENTION_REFERENCE_V352.md)
- [Phase C — equal magnitude, different axial position](./IK_M2_V351_REFERENCE_REVIEW/PHASE_C_EQUAL_MAGNITUDE_DIFFERENT_AXIS_RESULTS.md)
- [Phase E — equal-size perturbations](./IK_M2_V351_REFERENCE_REVIEW/PHASE_E_EQUAL_SIZE_PERTURBATION_RESULTS.md)
- [Phase F — monadic trajectories](./IK_M2_V351_REFERENCE_REVIEW/PHASE_F_MONADIC_TRAJECTORY_RESULTS.md)
- [Phase G — stable non-equal profiles](./IK_M2_V351_REFERENCE_REVIEW/PHASE_G_GENERAL_AXIS_GEOMETRY_RESULTS.md)
- [Window aggregation-order results](./IK_M2_V351_REFERENCE_REVIEW/WINDOW_AGGREGATION_ORDER_REFERENCE_RESULTS.md)

The fixtures are mathematical and synthetic. They establish the stated
projection and reconstruction limits, not empirical domain validity.
