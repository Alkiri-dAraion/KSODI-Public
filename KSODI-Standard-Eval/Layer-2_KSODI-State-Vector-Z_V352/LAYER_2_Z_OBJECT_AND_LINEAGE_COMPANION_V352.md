# Layer 2 Z Object and Lineage Companion V3.52

## 1. Purpose and authority boundary

This additive companion explains how the unchanged V3.51 Z Method maps five
typed Layer-1 result records into one Z assembly, typed Z record and later
derived or displayed objects.

The versioned
[`KSODI_State-Vector-Z_V351.md`](./KSODI_State-Vector-Z_V351.md) remains
authoritative for identity alignment, completeness, partial projections,
dynamics, norms, windows and downstream boundaries. The adjacent V3.51
implementation companion remains the conditional schema and conformance basis.
This file changes no formula, status family, gate or layer dependency.

## 2. Objects that must remain distinguishable

```text
domain-native occurrence or object
retained carrier and revision
declared Layer-1 target event / observed unit
five operator applications
five typed operator-result records
Z assembly application
typed Z record R_Z
complete numeric Z, when valid
partial Z diagnostic, when separately declared
Delta Z / Delta2 Z / Delta T_Z records
movement-norm result
window or Hangar derived object
assistive interpretation
human/governance display projection
```

These objects may be stored together, but their identities and roles must
remain logically recoverable. A Z record is not a sixth coordinate, native
occurrence, participant state, TIE, chart point or Controller decision.

Equal coordinate vectors do not merge target events or Z records. Equal
display points do not establish equal profiles, evidence, status histories or
provenance.

An antecedent, correction, uptake, revision, exposure or other directed
relation may link the same records. Preserve that relation as its own typed
record with direction, evidence cutoff and provenance. Do not infer it from
coordinate equality, projection equality or temporal adjacency, and do not
encode the relation type as another Z coordinate. Likewise, equal Z records or
distributions do not establish equal causal mechanisms or intervention
responses; a claim of that kind requires a separately declared model and
preservation contract.

## 3. Five inputs and one assembly

One Z assembly consumes exactly one final static result record for each of K,
S, O, D and I. Each coordinate input retains or recoverably references:

```text
operator_result_record_id
operator_application_id or a compatible legacy evaluation_id
operator and method version
target_event_id and observed_unit_id
source attribution, trajectory and local index
operator profile and concrete measurement-basis instance
typed_result_status and reason, or the V3.51 schema field result_status
full-precision result only when numeric
instrument/run/model/version/configuration references where applicable
native evidence, transformations and known loss
processing/workflow state separately from Method status
reverse provenance links
```

Layer 1 uses `typed_result_status` as the explicit logical field name. The
unchanged V3.51 Layer-2 implementation companion uses `result_status` for the
same four-value controlled Method domain. An implementation may retain that
versioned physical field name, but it must declare the crosswalk and must not
create a second status family.

An existing V3.51 `coordinate_record_id` may satisfy the logical result-record
identity. An existing `evaluation_id` may satisfy the application identity
only when it is unique and bound to the exact target, method, profile, basis,
evidence and execution. Missing logical identity is not repaired by using the
target event ID for every role.

The Z assembly then preserves:

```text
z_assembly_id
z_record_id
z_method_version
target, source and trajectory identity
ordered coordinate_result_record_ids[K,S,O,D,I]
identity gate and reason
T_Z status vector
A_Z numeric-availability mask
complete gate and Z state
complete_z_value only when valid
assembler profile and execution fingerprint
created_at / observation cutoff under declared clock policy
provenance and reverse links
```

One physical row may carry assembly and result fields. Their logical roles
must remain distinguishable.

## 4. Typed assembly states

The valid Layer-1 result statuses remain:

```text
numeric
not_selected
not_observable
not_applicable
```

The mandatory status vector is:

```text
T_Z = (tau_K, tau_S, tau_O, tau_D, tau_I)
```

The binary mask is derived:

```text
A_X = 1 iff tau_X = numeric, else 0
A_Z = (A_K, A_S, A_O, A_D, A_I)
```

`A_Z` cannot replace `T_Z`; all three non-numeric states map to the same mask
bit. Processing failure, incomplete emission and unresolved identity/review
state are not extra Layer-1 statuses.

Distinguish at least:

```text
valid typed Z record, complete numeric Z
valid typed Z record, not complete
invalid assembly attempt / assembly error
```

An assembly error produces no valid method-level `R_Z` and cannot enter
partial, dynamic, window, Hangar or downstream calculations.

## 5. Representation and normalization lineage

The word “normalization” is insufficient without its stage and operands.
Preserve:

```text
Layer-1 profile-native observation
  -> declared operator transform / normalization
  -> full-precision typed operator result in [0,1], where numeric
  -> ordered Z assembly without new coordinate renormalization
  -> complete or partial Z object under its exact contract
  -> separately named Z movement and normalized movement metric
  -> display selection, chart mapping and rounding
```

The `[0,1]` coordinates handed to Z are Method results, not display-scaled
points. Z assembly does not renormalize an incomplete active set into a false
complete state.

For complete comparable states:

```text
Drift_L1_norm = sum_X |Delta Z_X| / 5
Drift_L2_norm = sqrt(sum_X Delta Z_X^2) / sqrt(5)
```

For a fixed declared partial set `M`, the denominators are `|M|` and
`sqrt(|M|)`, and `M` remains part of the result identity. These mathematical
normalizations remain distinct from later display mapping.

Every display or assistive view records:

```text
display_projection_id and version
source Z/result IDs
selection and aggregation policy
scale, axis, clipping, colour and rounding policy
typed-state representation
known omission and information loss
reverse route
```

A display value never becomes a Z, Delta, norm or IK operand.

## 6. Numeric movement and categorical transition

Complete `Delta Z` requires two complete, comparable, same-trajectory Z
records. Complete `Delta2 Z` requires three corresponding states.

```text
Delta Z(k) = Z(k) - Z(k-1)
```

A transition such as:

```text
not_observable -> numeric
numeric -> not_applicable
```

is retained in `Delta T_Z`. It is not numeric movement from or to zero. If a
coordinate becomes non-numeric, complete `Delta Z` is not applicable even
when a fixed partial diagnostic could be declared separately.

## 7. Derived-object and window boundary

Each partial projection, comparison, norm, window and Hangar view is a derived
object with its own identity and exact operands.

For a window retain:

```text
window_result_id and window profile/version
trajectory and ordered candidate members
included and excluded Z record IDs with reasons
status partitions and coverage
aggregation function and order
complete versus fixed-partial basis
provenance and reverse links
```

`derive_then_aggregate` and `aggregate_then_derive` are different operations.
Complete points, partial-mask strata and window aggregates are not silently
mixed in one Hangar point cloud. No aggregate is written back as the canonical
state of a member or participant.

## 8. Visual projection contract

A selected V3.52 Z visual should allow a reader to answer:

1. Which target and source-local position does the point represent?
2. Which five coordinate result records were assembled?
3. What are `T_Z`, `A_Z`, identity-gate and complete-gate states?
4. Is the displayed object complete Z, a fixed partial projection, numeric
   movement, a categorical transition, a window object or only a view?
5. Which full-precision values, metric, dimension and rounding produced the
   mark?
6. Where does the reverse route stop because evidence was unavailable,
   deleted or transformed with loss?

Colour may assist but must not be the only status carrier. A five-axis polygon
or point must not connect non-numeric coordinates as if they were zero.

## 9. Minimum conformance checks

- five coordinate records share the exact target, source/trajectory and local
  position required by the identity gate;
- `typed_result_status` and the carried V3.51 `result_status` field are
  explicitly crosswalked to one controlled Method domain;
- exactly one final static result record exists per operator;
- `T_Z` preserves all typed statuses and `A_Z` is derived from it;
- complete Z opens only for five numeric aligned results;
- partial Z declares a non-empty fixed ordered `M` and preserves omitted
  statuses;
- assembly, result, partial, dynamic, norm, window and view identities remain
  distinct;
- profile-native, transformed, full-precision result and display stages remain
  reconstructible;
- complete Delta/norm calculations never use a non-numeric coordinate or an
  incompatible predecessor;
- categorical status transitions never become numeric drift;
- displayed marks return to exact Z and coordinate-result records;
- linked relation records remain directed and separately typed rather than
  being reconstructed from equal values or temporal adjacency;
- Z makes no causal- or intervention-preservation claim without a separate
  declared model contract;
- Z does not define IK, R_0, IK_rel or R-family semantics;
- no Observer result grants Controller or intervention authority.

## 10. Non-activation boundary

This companion does not standardize a physical database, API, service,
dashboard, chart library, imputation profile, residualization rule, TIE
registry, corridor, R-family branch or Controller. Those require their own
versioned decisions and evidence.
