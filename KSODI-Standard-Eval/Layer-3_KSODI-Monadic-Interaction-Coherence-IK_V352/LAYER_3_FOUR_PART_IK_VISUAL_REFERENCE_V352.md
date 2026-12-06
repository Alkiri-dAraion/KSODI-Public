# Layer 3 Four-Part IK Visual Reference V3.52

## 1. Purpose

This selected V3.52 content-and-layout reference turns the Layer-3 visual
contract into one coherent four-part reading surface. It uses exact synthetic
V3.51 reference cases and keeps every compact mark connected to complete
labelled Z, profile identity, full precision and evidence provenance. A later
graphical or HTML implementation remains open.

The four panels answer different questions:

```text
A — What does the IK-Gesamtbild contain?
B — Which different Z states can the visible readings collapse?
C — Which different paths can the same endpoint or net result hide?
D — What changes when the profile changes but Z does not?
```

The controlled German term `IK-Gesamtbild` remains visible beside technical
`ik_joint_evaluation_view`. No panel creates an `IK-Gesamtwert` or a preferred
direction of movement.

## 2. Declared synthetic evidence bundle

Panels A, B and D use exact Phase-G controls:

```text
G_K_ONLY = (1,0,0,0,0)
G_I_ONLY = (0,0,0,0,1)
```

Panel C uses exact Phase-F direct and detour trajectories `F04` and `F05`.
All cases are complete, numeric and synthetic. They test mathematical
distinguishability and reconstruction; they do not represent empirical people,
quality, truth or intervention outcomes.

## 3. Panel A — the `IK-Gesamtbild`

Question: Which jointly navigable readings describe one exact complete Z under
the declared equal-weight profile?

```mermaid
flowchart LR
    Z["G_K_ONLY<br/>Z = 1,0,0,0,0"] --> W["IK_w<br/>0.20"]
    Z --> M["IK_M2<br/>0.447214"]
    Z --> R["IK_ref<br/>0.20"]
    Z --> A["AxisDev_ref<br/>0.40"]
    W --> V["IK-Gesamtbild"]
    M --> V
    R --> V
    A --> V
```

| Reading | Role | Published reference value (12 decimal places) |
| --- | --- | ---: |
| `IK_w` | primary active weighted projection | `0.200000000000` |
| `IK_M2` | primary normalized complete-state magnitude | `0.447213595500` |
| `AxisDev_ref` | primary fixed-reference deviation | `0.400000000000` |
| `IK_ref` | derived fixed-reference position | `0.200000000000` |

The displayed six-decimal labels are views. The table retains the published
twelve-decimal reference values. `IK_ref` remains a support coordinate, not a
fourth independent confirmation.

Human/governance reading: “This one state has a low equal-weight position, a
larger complete magnitude and a visible departure from the equal-coordinate
reference. Return to Z to see that K, rather than another coordinate, carries
the value.”

## 4. Panel B — same visible bundle, different labelled Z

Question: Can the complete four-reading display identify which operator
coordinate produced the state?

```mermaid
flowchart LR
    K["G_K_ONLY state<br/>Z = 1,0,0,0,0"] --> B["same visible bundle<br/>four IK readings"]
    I["G_I_ONLY state<br/>Z = 0,0,0,0,1"] --> B
    B --> V["identical compact view<br/>0.20 / 0.447214<br/>0.20 / 0.40"]
```

| State | `IK_w` equal profile | `IK_M2` | `IK_ref` | `AxisDev_ref` |
| --- | ---: | ---: | ---: | ---: |
| `G_K_ONLY` | `0.200000000000` | `0.447213595500` | `0.200000000000` | `0.400000000000` |
| `G_I_ONLY` | `0.200000000000` | `0.447213595500` | `0.200000000000` | `0.400000000000` |

The four displayed values are identical. The labelled Z states are not. The
visual therefore shows a collision badge and keeps both source-record IDs;
it must not select one state as the hidden explanation of the other.

Human/governance reading: “The compact IK picture alone cannot tell whether K
or I produced this pattern. The return to complete Z is part of the result, not
an optional technical appendix.”

## 5. Panel C — same endpoints, different path

Question: Can equal start, end and net result establish that two developments
took the same route?

```mermaid
flowchart LR
    S["same start"] --> D1["F04 direct<br/>middle"] --> E["same end"]
    S --> D2["F05 detour<br/>middle"] --> E
```

| Trajectory | Middle state | Net displacement | Path length | L2 norm of ordinal `Delta2 Z` |
| --- | --- | ---: | ---: | ---: |
| `F04` direct | `(0.75,0.8,0.5,0.2,0.25)` | `0.141421356237` | `0.141421356237` | `0` |
| `F05` detour | `(0.7,0.9,0.5,0.2,0.2)` | `0.141421356237` | `0.282842712475` | `0.244948974278` |

Both trajectories start at `(0.8,0.8,0.5,0.2,0.2)` and end at
`(0.7,0.8,0.5,0.2,0.3)`. They share net `Delta Z` and every net scalar change.
The detour is twice as long and changes direction.

Human/governance reading: “The same arrival point does not reconstruct the
journey. The ordered states and signed transitions remain available.”

No elapsed time is declared. The second difference is ordinal and is not
physical acceleration, Pace or an R-family result.

## 6. Panel D — same Z, different declared profile

Question: Does a changed `IK_w` necessarily mean that the observed state
moved?

`G_K_ONLY=(1,0,0,0,0)` remains fixed:

```mermaid
flowchart LR
    Z["same G_K_ONLY"] --> E["equal<br/>IK_w 0.20"]
    Z --> K["K-peak<br/>IK_w 0.60"]
    Z --> I["I-peak<br/>IK_w 0.10"]
```

| Profile | Weights `(K,S,O,D,I)` | `IK_w` | State movement? |
| --- | --- | ---: | --- |
| equal | `(0.2,0.2,0.2,0.2,0.2)` | `0.200000000000` | no |
| K-peak | `(0.6,0.1,0.1,0.1,0.1)` | `0.600000000000` | no |
| I-peak | `(0.1,0.1,0.1,0.1,0.6)` | `0.100000000000` | no |

Complete Z, `IK_M2`, `IK_ref` and `AxisDev_ref` are unchanged. The different
`IK_w` values belong to different projection questions. A view labels the
profile transition and must not draw it as `Delta Z`.

Human/governance reading: “The observation did not move; the weighting lens
changed.”

## 7. Shared reverse-navigation footer

Every panel ends in the same reconstruction route:

```mermaid
flowchart TD
    V["panel / policy"] --> R["IDs / precision"]
    R --> A["IK / profile / geometry"]
    A --> Z["Z / coordinates"]
    Z --> O["operators / statuses"]
    O --> E["evidence / loss"]
```

The drill-down preserves:

```text
panel and display policy
component result IDs and full precision
IK application, profile and reference geometry
exact Z revision and ordered coordinate-result IDs
operator applications, bases and statuses
admitted evidence, transformations and known loss
```

Where earlier material was unavailable or not retained, the route ends with a
typed loss boundary rather than a reconstructed fiction.

## 8. Two audience projections over one record bundle

| Human / governance surface | Developer / auditor drill-down |
| --- | --- |
| narrative question per panel | application, result, Z and profile IDs |
| full-precision values available on demand | exact operands, formulas and numeric policy |
| collision/path/profile warning in plain language | compatibility, membership and processing-order records |
| return-to-Z and evidence action | display mapping, provenance and loss fields |

The approachable surface and technical surface are not competing results.
They are audience-relative projections of the same governed record bundle.

## 9. Layout and accessibility contract

For a later graphical or HTML rendering:

- use a stable 2x2 panel order: Gesamtbild, collision, path, profile;
- repeat object and profile IDs in text, not colour alone;
- preserve signed direction and coordinate labels;
- expose twelve-decimal or stored full precision through drill-down;
- use colour only as a redundant cue;
- provide a text/table equivalent for every graphic;
- keep the reverse-navigation footer visible from every panel;
- do not place a traffic light, quality label or preferred target direction on
  any IK reading without a separate authorized empirical contract.

## 10. Selection boundary

This is the selected content-and-layout reference for the V3.52 Layer-3
primary visual. It does not prescribe a dashboard framework, CSS theme, chart
library, database or permanent product UI. A polished graphical or HTML asset
may later implement this contract for an approachable research surface and a
technical/governance surface without changing the underlying Method results.

## 11. Evidence anchors

- [Phase F trajectory results](./IK_M2_V351_REFERENCE_REVIEW/PHASE_F_MONADIC_TRAJECTORY_RESULTS.md)
- [Phase G profile and coordinate-identity results](./IK_M2_V351_REFERENCE_REVIEW/PHASE_G_GENERAL_AXIS_GEOMETRY_RESULTS.md)
- [Layer 3 projection-loss reference](./LAYER_3_IK_GESAMTBILD_AND_PROJECTION_LOSS_REFERENCE_V352.md)
- [Layer 3 object and lineage companion](./LAYER_3_IK_OBJECT_AND_LINEAGE_COMPANION_V352.md)
