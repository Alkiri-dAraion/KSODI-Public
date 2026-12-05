# Layer 3 IK Object and Lineage Companion V3.52

## 1. Purpose and authority boundary

This additive companion explains how the unchanged V3.51 IK Method maps one
complete typed Z record and one declared profile into separately typed IK
results and optional views.

The adjacent V3.51 IK Method remains authoritative for formulas, eligibility,
comparability, dynamics, windows and downstream boundaries. Its implementation
companion remains the conditional schema and conformance basis. This file
changes no formula, profile, status family, gate or layer dependency.

## 2. Objects that must remain distinguishable

```text
native occurrence and retained carrier
declared target event / observed unit
five operator applications and typed results
typed Z assembly and complete Z record
IK application under one question and profile
IK_w component result
IK_M2 component result
IK_ref derived support-coordinate result
AxisDev_ref component result
IK-Gesamtbild / ik_joint_evaluation_view
trajectory or window result, where separately declared
assistive interpretation
human/governance display projection
```

These objects may be stored together, but their identities and roles remain
recoverable. An IK result is not the target event, Z record, profile, joint
view, chart mark or decision.

Equal values do not merge records. Equal joint-view values do not establish
equal labelled Z, trajectory, evidence, uncertainty or meaning.

## 3. One application and its result family

An IK application consumes one exact eligible Z record and declares:

```text
ik_application_id
target_event_id and observed_unit_id
z_record_id and exact z_revision
ik_method_version
question_id and purpose
ik_profile_id and version
weight vector, where IK_w is selected
fixed_reference_geometry_id and version
numeric policy and full-precision policy
evidence cutoff and execution identity
provenance and reverse links
```

Its separately typed result records retain at least:

```text
ik_result_id
ik_application_id
result_kind
typed_result_status and reason
full_precision_result only when numeric
formula and mathematical_normalization_id
exact operands and profile/reference identity
comparison and window identity, where applicable
created_at under the declared clock policy
provenance and known loss
```

One physical record may carry several component fields. Their logical result
identities and dependencies remain distinguishable.

## 4. Primary readings and derived support coordinate

`IK-Gesamtbild` is the controlled German human/governance name selected for
the jointly navigable view; `ik_joint_evaluation_view` is its language-neutral
technical identifier. No English display phrase is treated as an exact
replacement. The two names refer to the same view at different interfaces,
not to two result objects.

The three primary readings are:

| Reading | Question answered | Required retained context |
| --- | --- | --- |
| `IK_w` | Where does complete Z project under the active declared weights? | exact weight profile and complete labelled Z |
| `IK_M2` | What is the normalized magnitude of complete Z? | complete labelled Z and mathematical normalization |
| `AxisDev_ref` | How far is complete Z from the fixed reference diagonal? | fixed-reference geometry and complete labelled Z |

`IK_ref` is the derived position on the fixed reference diagonal. It is
retained for reproducibility and visualization but is not a fourth independent
confirmation. Under the fixed V3.51 geometry:

```text
IK_M2^2 = IK_ref^2 + AxisDev_ref^2
```

The IK-Gesamtbild records this dependency rather than presenting four
independent votes.

## 5. Typed eligibility and result state

Canonical complete-state IK requires an eligible complete numeric Z record
and every identity/profile condition of the selected result kind. A valid
typed Z record that is not complete cannot be repaired through zero filling,
imputation or event-wise renormalization.

Keep at least these states distinct:

```text
numeric canonical component result
not_selected
not_observable
not_applicable
invalid application or processing failure outside Method status
```

A separately declared fixed-set reduced `IK_w^[M]` is a different projection
question with its own profile and active coordinate set. It is not canonical
IK and does not make an incomplete Z complete.

## 6. Projection and collision preservation

Every component result records what it compresses. At minimum:

```text
IK_w
  loses complete coordinate shape and cannot identify which coordinates moved

IK_M2
  loses direction, coordinate labels and fixed-reference position

IK_ref
  loses off-axis shape and is a derived support coordinate

AxisDev_ref
  loses direction and coordinate labels of the deviation

IK-Gesamtbild scalar bundle
  still loses permutations and other distinguishable complete-Z arrangements
```

A collision record or view references all distinguishable source Z/result
identities. It must not choose one source state as the hidden “real” state.

## 7. Profile identity and state identity

Changing only the weights can change `IK_w` while complete Z and `IK_M2`
remain unchanged. Record profile change separately from state movement:

```text
same z_record_id + different profile_id
  -> different projection question
  -> no Delta Z
```

For source-local comparable `Delta IK_w`, both endpoints use the exact same
stable complete profile and active set. If weights change, do not report the
difference as canonical state movement. Retain the two profiles and, where
needed, decompose state and profile effects under a separately declared
analysis.

## 8. Trajectory and path identity

A trajectory result retains:

```text
trajectory_id and ordered z_record_ids
stable profile/reference identities
signed Delta Z records
component histories at full precision
net displacement and path length, when selected
signed ordinal Delta2 Z, when selected
position and transition provenance
```

Equal start/end states, equal net changes or equal scalar histories do not
merge trajectories. Path length, intermediate excursion, moving coordinates
and direction change remain separately inspectable.

Without a clock contract, ordinal position and `Delta2 Z` do not establish
elapsed time, speed, acceleration, Pace or rhythm.

## 9. Representation and display lineage

Preserve the following stages:

```text
profile-native Layer-1 observation
  -> full-precision typed operator results
  -> complete typed Z
  -> declared IK calculation / mathematical normalization
  -> full-precision typed IK component result
  -> selected joint or component view
  -> display scaling, rounding, colour and label
```

Every display records:

```text
display_projection_id and version
source ik_result_ids and z_record_id
selection and aggregation policy
scale, clipping, axis, colour and rounding policy
typed-state representation
declared omission and known loss
reverse route
```

Display normalization never overwrites or becomes a Method operand.

## 10. Window boundary

Each window or aggregate has its own identity, ordered member set, exclusions,
coverage, aggregator and processing order. Preserve separately:

```text
derive_then_aggregate
aggregate_then_derive
```

An equal result between the two orders does not prove equal members. A window
result is not written back as the state of a target event or participant.

## 11. Visual acceptance questions

A selected V3.52 visual should allow a reader to answer:

1. Which exact Z record and profile produced this result?
2. Is the mark `IK_w`, `IK_M2`, `IK_ref`, `AxisDev_ref` or a joint view?
3. Is the value full precision, mathematically normalized, rounded or display
   mapped?
4. Which other Z states, paths or profiles can produce the same visible value?
5. Can the reader return to labelled Z, operator results and admitted evidence?
6. Where does the return path stop because material was unavailable, deleted
   or transformed with declared loss?

Colour may assist but is not the sole carrier of result kind or status.

## 12. Minimum conformance checks

- the application references one exact eligible Z revision;
- result kind, Method version, profile and reference geometry are explicit;
- `IK_w`, `IK_M2` and `AxisDev_ref` remain the three primary readings;
- `IK_ref` remains derived and is not reported as independent confirmation;
- raw/full-precision result and display value are separate;
- equal projected results do not merge distinguishable Z records;
- profile change is not reported as state movement;
- trajectory summaries retain ordered members and signed movements;
- window results retain member/exclusion and processing-order identity;
- every view has a reverse route to Z, operator results and evidence;
- no IK result opens or replaces `R_0`;
- no observation or view authorizes intervention.

## 13. Deliberate exclusions

This companion does not standardize a database, dashboard, alert threshold,
learned axis, question-specific corridor, rich IK successor, TIE registry,
R-family branch or Controller. Those remain implementation decisions or later
research under their own versioned contracts.
