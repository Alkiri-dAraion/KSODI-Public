# Layer 3 Typed Record Matrix and Retention Reference V3.52

## 1. Purpose

This additive reference explains how existing typed KSODI records may be
arranged as a table or matrix-shaped view without becoming a new measurement,
formula or source object. It also shows which comparisons remain possible
when purpose-, law- or governance-bound retention no longer permits keeping
the native language carrier.

The unchanged V3.51 Method remains authoritative. This reference adds no IK,
Z, `R_0` or `IK_rel` formula, threshold, profile or status.

## 2. Identity boundary

Every K/S/O/D/I, Z, IK, `R_0` or `IK_rel` result is a separately identified,
typed, source-related derived object. It is not automatically the occurrence
or transient observed object from which it was derived:

```text
occurrence
  != observed target or future TIE
  != operator application and result
  != typed Z record
  != IK application and result
  != relational gate or projection result
  != display view
```

A result can later be carried into a new interaction. For example, an IK
report may be shown to a reviewer and receive a response. That later exposure
is a new occurrence and may become a new observed target under its own
question, profile, access boundary and provenance. It does not merge the new
target identity with the earlier result identity.

Compactly:

> Every result is addressable in relation to its observed target and may later
> carry a new target occurrence; not every result is automatically that target
> or a new TIE.

V3.52 uses this future-facing vocabulary only to protect identities. It does
not activate the V3.60 TIE type system or registry.

## 3. A typed record table is a view over records

An implementation may arrange ordered records as rows and the five operator
positions as columns:

| Record | Cutoff | K | S | O | D | I | Native-source availability | Current source access |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `N01` | `t1` | `numeric(0.80)` | `numeric(0.60)` | `numeric(0.40)` | `numeric(0.20)` | `numeric(0.10)` | `retained` | `permitted` |
| `N02` | `t2` | `numeric(0.10)` | `numeric(0.20)` | `numeric(0.40)` | `numeric(0.60)` | `numeric(0.80)` | `deleted_after_derivation` | `not_possible` |
| `N03` | `t3` | `numeric(0.80)` | `numeric(0.90)` | `not_observable` | `numeric(0.85)` | `numeric(0.10)` | `retained_restricted` | `not_permitted` |

The table does not replace the underlying result records. Every cell retains
or resolves to at least:

```text
operator and application identity
typed_result_status and reason
full_precision_result only when status = numeric
target, trajectory position, cutoff and profile
concrete basis and admitted-evidence references
instrument and transformation versions
native-source availability and permitted reuse
known loss and reverse-provenance boundary
```

Only rows and columns declared comparable and numeric may be exposed as a
numerical matrix. `not_selected`, `not_observable`, `not_applicable`, missing,
excluded or processing-error states are never replaced with zero.

Time is not added as a sixth operator column. It orders occurrences, cutoffs,
records, windows, revisions and relations under the applicable temporal
contract.

## 4. Numeric example: same scalar, distinguishable state

Under the equal complete profile

```text
w = (0.2, 0.2, 0.2, 0.2, 0.2)
```

the first two rows have:

```text
Z_N01 = (0.8, 0.6, 0.4, 0.2, 0.1)
Z_N02 = (0.1, 0.2, 0.4, 0.6, 0.8)

IK_w(N01) = 0.42
IK_w(N02) = 0.42
```

The equal projection does not merge the states. Their labelled coordinates
and signed movement remain distinguishable:

```text
Delta Z = Z_N02 - Z_N01
        = (-0.7, -0.4, 0.0, +0.4, +0.7)
```

The same calculation performed row by row or through the corresponding
numeric matrix must return the same two IK projections. Matrix arrangement is
therefore a representation of retained operands, not a second measurement.

For `N03`, complete numeric Z and canonical IK do not exist because O is
`not_observable`. The typed record remains informative. A separately declared
reduced diagnostic would answer a different question and cannot repair or
replace canonical IK.

## 5. Human example: polite form without attributable grounding

Consider a declared observation window in a clinician-patient conversation.
Several contributions may be polite, well structured and locally clear while
no attributable clinical source, examination result or other admitted
grounding is observable for the exact question. Across several cutoffs the
records may therefore show high or stable K, S and D, repeated low I, and O as
`not_observable`.

That pattern may support a bounded statement such as:

> Across the declared window, the contributions remain understandable and
> interactionally approachable, while no admitted grounding basis and no new
> information contribution are observable for the exact clinical question.

It does not establish that somebody is “only being nice”, does not identify a
hidden intention or competence, and does not determine that an examination or
intervention is medically required. Clinical interpretation and action remain
separately authorized human responsibilities under applicable professional,
legal and organizational rules.

The example also protects a downstream boundary: low or absent movement can
itself be observation-worthy. A repeated, polished or adversarial contribution
must not disappear merely because a later gate is open, closed or never
evaluable.

## 6. Retention and permitted reuse

Rich typed records do not authorize maximal raw-language retention. An
implementation declares at least:

```text
native_source_availability =
  retained
  | retained_restricted
  | externally_recoverable
  | deleted_after_derivation
  | never_available
  | unknown

current_source_access =
  permitted
  | not_permitted
  | not_possible
  | unknown

permitted_reuse =
  exact_replay
  | same_profile_comparison
  | derived_record_comparison_only
  | display_only
  | prohibited
```

If the native source is no longer available, an earlier accepted typed result
may remain comparable under its original declared contract where law,
governance and purpose permit. That does not permit:

- re-running a new detector or profile against unavailable source content;
- repairing a missing evidence field from a later interpretation;
- reconstructing the original wording from a derived vector;
- claiming that a hash, locator or provenance pointer preserves semantics;
- applying the record to a new question outside its permitted reuse boundary.

Retention of derived records remains subject to minimization, access,
re-identification, deletion and purpose-limitation controls. Removing the raw
carrier does not make derived records anonymous or harmless.

`retained_restricted` states only that a source still exists under a declared
restriction. It does not establish current access. Availability, permission
and purpose are therefore represented separately; source remeasurement
requires all three to permit the exact operation.

## 7. Pseudocode

```text
function arrange_typed_view(ordered_records):
    for record in ordered_records:
        require stable target, position, cutoff and profile identities
        preserve five typed operator cells in K,S,O,D,I order
        preserve native_source_availability, current_source_access
        and permitted_reuse
    return view_over_record_ids

function complete_z(typed_row):
    if every selected required cell has status numeric:
        return numeric Z with exact coordinate-result references
    return typed incomplete Z with propagated status and reasons

function canonical_ik(typed_row, ik_profile):
    z = complete_z(typed_row)
    if z is not complete:
        return typed non-result; never substitute zero
    require compatible profile, numeric policy and coordinate order
    return full_precision dot(ik_profile.weights, z)

function reuse_allowed(record, requested_operation):
    require requested_operation is covered by record.permitted_reuse
    if requested_operation requires source remeasurement:
        require native source is retained
        require current source access and purpose permit the exact operation
    return decision with reason
```

This pseudocode is an implementation bridge, not a database schema or a new
Method algorithm. A cross-layer pseudocode language remains later work.

## 8. Five small reference checks

The companion script
[`calculate_typed_record_matrix_reference.py`](./calculate_typed_record_matrix_reference.py)
performs five deterministic checks:

1. row-wise and matrix-shaped calculation return the same `IK_w` values;
2. `not_observable` prevents complete Z and canonical IK rather than becoming
   numeric zero;
3. equal IK projections retain two distinguishable labelled Z rows and signed
   movement;
4. `deleted_after_derivation` permits only the explicitly declared derived
   comparison and prevents source remeasurement.
5. `retained_restricted` does not permit source remeasurement without a
   separate current-access decision.

Expected compact output:

```text
PASS 5/5
IK_w N01 = 0.420000000000
IK_w N02 = 0.420000000000
N03 canonical IK status = not_observable
N02 derived comparison = allowed
N02 source remeasurement = denied
N03 restricted-source remeasurement = denied
```

Passing these checks demonstrates the stated record-typing and representation
behavior only. It does not validate K/S/O/D/I, IK, a domain profile, source
deletion, a medical use, `R_0`, `IK_rel` or an implementation runtime.

## 9. Downstream handoff boundary

Layer 2 may reference this table-shaped view as a presentation of typed Z
records. Layer 4 may use compatible complete movement operands and must retain
gate-excluded movement, near-stillness, non-results and exclusion reasons.
Layer 5 may consume only the exact handoff permitted by its own contract.

The table does not itself open `R_0`, create relational evidence or authorize
`IK_rel`. Formal matrix mathematics, question-specific gate specialization
and R-family use remain V3.53/V3.60 research.

## 10. Release boundary

This additive V3.52 reference clarifies object identity, typed representation,
retention and reconstruction limits. It does not change the V3.51 formulas,
statuses, thresholds, comparison rules, implementation authority, release
selection, tag, GitHub Release or DOI.
