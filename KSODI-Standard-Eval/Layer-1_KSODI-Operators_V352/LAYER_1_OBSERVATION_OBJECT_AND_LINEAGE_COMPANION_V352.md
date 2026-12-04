# Layer 1 Observation Object and Lineage Companion V3.52

- **Version role:** additive V3.52 reader and implementation companion to the
  unchanged V3.51 Layer-1 methods and companions.
- **Method boundary:** no operator, formula, Source-Need Gate, profile or
  typed-result vocabulary is changed.
- **Implementation boundary:** logical object and lineage requirements only;
  no database, programming language, detector or interface is prescribed.

## 1. Purpose and authority boundary

The fixed V3.51 K/S/O/D/I methods remain authoritative for their observable
questions, declared target events, profiles, applicability, formulas, typed
results and non-claims. This V3.52 companion adds one shared lineage seam for
implementations, records and visual projections. It does not redefine an
operator and does not make one database, programming language, carrier,
detector or user interface canonical.

Its question is:

> Which domain-native object or occurrence was resolved into the declared
> Layer-1 target, which operator application produced which typed result, and
> which later projection displays that result with what loss?

The complete V3.60 TIE, registry, lifecycle, Slice, Bridge, corridor and
R-Family grammar remains outside this companion.

### Layer-1 TIE-facing reading

At Layer 1, one source-attributed or provisionally attributable target event
may receive five distinguishable K/S/O/D/I applications and typed results.
The future TIE is neither an operator application nor an operator-result
record. This short translation repeats the layer boundary for readers; it does
not create a second TIE definition or activate the V3.60 object grammar.

## 2. Objects that must remain distinguishable

```text
domain-native object or occurrence
!= persistent source record
!= declared Layer-1 target event
!= evidence or derived segment
!= operator application
!= typed operator-result record
!= window or Hangar-derived object
!= display projection
```

One technical row may store several identifiers. That storage convenience
does not merge their identities. Equal text, equal source bytes, equal numeric
results or equal displayed marks do not establish equal occurrence, target,
application, result record or provenance.

For the fixed V3.51 methods, one explicitly identified, source-attributed or
provisionally attributable target event remains the method-level evaluation
unit. V3.52 does not replace it with a generic TIE operand. The lineage seam
records how the implementation selected or resolved that target from its
native carrier and how later records derive from the application.

## 3. Resolution without premature TIE assignment

Every implementation declares the resolution at which its target is formed.
Useful labels may include:

```text
document
contribution
event
section
sentence
text_span
token
ocr_region
ocr_field
domain_declared_unit
```

The list is illustrative, not exhaustive and not a universal segmentation
ontology. A carrier segment, sentence, token, OCR region or field may be:

- the declared target event or observed unit;
- evidence used by a detector;
- a child or locator inside a larger target;
- a derived unit produced by preprocessing; or
- outside the admitted evaluation.

Its role must be declared. Merely detecting or storing the segment does not
make it a TIE, an entity, an operator result or a verified relation.

At minimum retain:

```text
native_object_id
native_object_revision or content identity
native_object_identity_status, including explicit provisional or unresolved state
native_occurrence_ref, where an occurrence is separately identifiable
first_detected_at and original_presence_status, where later discovery applies
candidate_resolution_status and role_assignment_status
ingress_route_status and intent_attribution_status, where investigated

target_event_id
observed_unit_id
observed_unit_type
resolution_profile_id and version
parent_object_id, where applicable
source_locator_or_span, where applicable
evidence_unit_ids, where applicable
```

`target_event_id` and `observed_unit_id` may intentionally refer to the same
implementation object when the declared profile makes them coextensive. The
record must state that mapping; equality must not be inferred merely because
one field was omitted.

Unknown, unregistered or only provisionally resolved material remains a
positive recordable case. An implementation may retain an opaque provisional
identifier and explicit identity status without inventing an entity, source or
final object type. This is not yet the fuller V3.60 registry lifecycle.

### 3.1 Unobserved and later-discovered candidates

Something may have entered the relevant carrier or working space accidentally,
deliberately or through an unknown route without being detected at the original
evidence cutoff. Its later discovery must not produce either of two false
claims: that the earlier Observer had observed it, or that it had not existed.

Distinguish at least:

```text
not_detected_at_original_cutoff
detected_but_role_unresolved
known_candidate_not_admitted
admitted_evidence_or_reference_member
later_discovered_from_preserved_carrier_or_trace
intent_or_ingress_route_unresolved
```

These are candidate-resolution, evidence-admission or reconstruction states;
they are not additional canonical K/S/O/D/I result statuses. In particular:

- no current record may pretend to enumerate material that was genuinely
  unobserved at that cutoff;
- a later discovery record identifies its discovery time, the earlier carrier
  or trace where recoverable, the instrument and query that exposed it, and
  the uncertainty of any reconstructed occurrence time;
- accidental, intentional, adversarial and benign ingress remain alternative
  explanations until attributable evidence distinguishes them;
- detection alone does not make the object the target event, a source entity,
  admitted operator evidence, an O reference member or a verified TIE; and
- a later operator assessment receives a new application/result identity and
  links back to the earlier record rather than overwriting it.

Operator-local consequences remain question-specific:

| Operator | Candidate boundary |
| --- | --- |
| `K` | A later-discovered context object may change a new assessment of the declared expected set or availability relation. It does not retroactively make the earlier K observation complete. |
| `S` | A newly detected segment, boundary or relation candidate remains outside the earlier admitted structural basis unless it was then observable and selected under that profile. |
| `O` | Raw, hidden or later-discovered source material does not enter the concrete reference instance until the Source-Need, visibility and admission route permits it. |
| `D` | A missed carrier unit is evidence about detector coverage or a later D reassessment; it is not silently inserted into the earlier detector result. |
| `I` | Material not visible or admitted at the cutoff cannot silently enter the earlier baseline. Later admission creates a new baseline instance and assessment. |

This boundary preserves the research value of unnoticed material without
claiming a time machine, hidden-state access or post-hoc original observability.

## 4. Shared application and result envelope

Every attempted Layer-1 operator application should store or recoverably
reference the following logical envelope. Physical field names may differ.

### 4.1 Identity and declared boundary

```text
operator_application_id
operator_id and method_version
target_event_id and observed_unit_id
source_entity_id or explicit unresolved/provisional-source status
source_attribution_status
trajectory_id and local_trajectory_index
global_event_index, where retained
question_or_purpose_id
evidence_cutoff
observer_vantage_id, where constitutive
```

### 4.2 Profile, basis and evidence

```text
operator_profile_id and version
measurement_basis_instance_id
applicability_profile_id and version
native_evidence_refs
evidence_unit_ids and exact locators
detector, carrier, segmenter or reference profiles where constitutive
normalization_or_transform_id and version
transform parameters and declared information loss
carrier_content_identity and decoding route, where constitutive
admitted_projection_id and exact instrument-input identity
semantic_measurement_anchor_id
```

The reusable profile and the concrete basis/evidence instance remain
different objects. A profile name does not prove which evidence or worker
configuration was actually used.

Carrier provenance is not established by hashing only a later rewritten or
normalized string. Where carrier integrity matters, the record must recover
the route from carrier bytes or native content through decoding and the
declared admitted projection to the exact instrument input.

### 4.3 Typed result and processing

```text
operator_result_record_id
typed_result_status
full_precision_result only when typed_result_status = numeric
status_reason
processing_status
processing_reason, where applicable
instrument_import_status, where technically relevant
instrument_call_status, where technically relevant
application_attempt_status
evidence_or_result_emission_status
calculation_precision_policy
implementation_id, code version and execution fingerprint
compatibility_decision_id and question/use scope
created_at or observation timestamp under a declared clock policy
```

An existing V3.51 `evaluation_id` may satisfy `operator_application_id` when
it is unique, stable and recoverably bound to the exact target, method,
profile, basis and evidence. Likewise, one physical row may carry application
and result identifiers. The logical roles must remain distinguishable even
when storage is not split across tables.

The common external Layer-1 result statuses remain:

```text
numeric
not_selected
not_observable
not_applicable
```

Only `numeric` carries a numeric operator value. A processing or configuration
failure produces no valid operator result and must not be invented as a fifth
Layer-1 result status, converted to zero or displayed as though the method had
observed absence.

An unresolved resolver, reviewer or identity state likewise remains attached
to the relevant resolution or review record unless the applicable Method
contract explicitly maps it to one of the four result statuses. It is not an
automatic fifth operator-result status.

Importing an instrument, calling it, attempting an application and fully
emitting evidence or a result are different technical events. An attempted or
partially emitted application may retain attributable partial evidence, but it
must not masquerade as a completed operator observation. Technical completion,
closure or replay protection also does not establish semantic correctness,
detector validity or Method validation.

The semantic measurement anchor states what question/basis the application is
about. The execution fingerprint states what actually ran. The compatibility
decision states whether particular records may be compared or assembled for a
declared use. None substitutes for the other two.

### 4.4 Derivation and reverse route

```text
derived_from_record_ids
predecessor_application_or_result_ids, where applicable
window_or_hangar_derivation_ids, where applicable
provenance_record_ids
reverse_links to native evidence and admitted basis
retention, access and deletion state or policy references
```

Correction, later-accessible evidence or longitudinal reconstruction creates a
new revision, assessment or attributable successor. It does not silently
rewrite the identity, evidence cutoff, observability or result of the earlier
application. The earlier and later records remain linkable and distinguishable.

## 5. Operator-specific mapping boundary

| Operator or gate | Existing V3.51 event-bound objects retained | V3.52 shared-lineage consequence |
| --- | --- | --- |
| `K` | target event, source/trajectory, context objects, scope, availability relation, observer vantage and K profile | context objects remain admitted evidence or scope members; they do not merge with the target or application |
| `S` | target event, carrier/payload, structural units/relations, resolution basis, S profile and applicability | native and derived segments retain their role and transformation route; a segment is not automatically the target |
| `O Source-Need Gate` | one event-bound gate record, policy, concrete reference instance, membership decisions and typed gate state | gate record, O application, O result, target event and display remain separate linked records |
| `O` | target event, concrete reference-space instance, candidate/admitted/delivered members and O profile | reference elements remain evidence-space members and do not become the target or a verified entity by inclusion alone; limited detector sensitivity/coverage under a valid profile may affect a valid value, while detector/configuration/calculation failure produces no valid O result |
| `D` | already admitted target event, carrier/detector units, native evidence, normalization route and D profile | detector and carrier units retain their subordinate evidence role unless another declared profile forms another target |
| `I` | target event, baseline profile, concrete baseline instance, admitted members, representation route and I profile | equal payload or equal I does not merge occurrences, baselines, applications or result records |

### 5.1 O sensitivity and processing boundary

A low valid numeric O value may reflect weak observable support, an unsuitable
admitted reference space, material outside that space or limited detector
sensitivity or coverage under an otherwise valid declared profile. Such a
value presupposes that the Source-Need Gate, identity, profile, configuration,
instrument route and calculation were valid for that application.

Invalid detector configuration, execution failure or calculation failure is a
processing failure and produces no valid O result. Required reference material
that cannot be inspected is `not_observable`; absence of a valid O-domain
basis is `not_applicable`. Neither case is numeric zero or merely "low O".

This distinction clarifies the V3.51 reading without altering the O formula or
Source-Need Gate.

The Source-Need Gate remains an O-specific applicability companion, not a
sixth operator and not a generic TIE admission gate.

## 6. Handoff to typed Z

Layer 2 may assemble one complete typed `Z` only from the exact five compatible
Layer-1 result records selected for the same declared source-attributed target
event and Z view. The handoff therefore retains:

```text
target_event_id
source_entity_id and trajectory_id
five operator_application_ids
five operator_result_record_ids
five typed_result_status values
profile and basis compatibility decision
assembly policy and provenance
```

No visualized coordinate, rounded value or early aggregate replaces a typed
operator result in Z assembly. A non-numeric coordinate remains typed and
visible; it is not zero-filled.

## 7. Visual projection contract

A visualization is a declared view over richer records, not another
measurement. Every Layer-1 displayed mark retains or can resolve:

```text
display_projection_id and version
source operator_result_record_id
typed_result_status
full-precision result, where numeric
rounding, scaling, clipping and label policy
aggregation or selection policy, if any
known presentation loss
drill-down route to application, profile, basis and evidence
```

Minimum display rules:

1. Do not plot `not_selected`, `not_observable`, `not_applicable` or processing
   failure as numeric zero.
2. Do not connect points across incompatible profiles, bases, trajectories or
   unresolved identity breaks as one continuous movement.
3. Do not let equal coordinates merge distinguishable events or applications.
4. Mark aggregation, rounding and projection loss.
5. Preserve source, target, time/order and profile filters needed to reconstruct
   the displayed selection.
6. Keep a human-readable explanation and a richer machine-readable record
   linked but distinguishable.

These rules permit later dot, bar, heatmap, trajectory, graph or point-cloud
views without making one visual grammar canonical.

## 8. Minimum conformance checks

Before a Layer-1 implementation or visual claims this V3.52 seam, check:

- same text under two event identities remains two applications;
- one event evaluated under two profiles remains two applications/results;
- one profile used with different concrete bases does not collapse the bases;
- native evidence, transformed operands, full-precision result and display are
  recoverably distinct;
- every numeric mark returns to a numeric typed result record;
- every non-numeric state remains non-numeric in export and display;
- processing failure cannot masquerade as an operator result;
- unresolved resolver/reviewer state cannot silently become another canonical
  operator-result status;
- import, call, attempt and full emission remain distinguishable;
- technical completion remains distinguishable from semantic correctness;
- carrier, decoded content, admitted projection and exact instrument input are
  recoverably linked where constitutive;
- semantic anchor, execution fingerprint and compatibility decision remain
  distinguishable;
- target, evidence segment, window object and display object remain typed;
- a later-discovered candidate remains distinguishable from material observed
  and admitted at the original cutoff;
- detection, role resolution, admission and intent attribution do not collapse;
- compatible Z assembly can select the exact five result records;
- a reverse route reaches the admitted evidence or records declared as no
  longer retained; and
- a later reassessment links to rather than overwrites the earlier evidence
  cutoff and result.

Passing these checks demonstrates bounded record-lineage behavior only. It
does not validate the operator, detector, profile, domain application or
future TIE architecture.

## 9. Non-activation boundary

This companion does not:

- change a V3.51 formula, threshold, weight, profile or applicability rule;
- activate TIE as a V3.52 method operand or require one TIE per segment;
- define a universal entity, event or document ontology;
- prescribe PostgreSQL, pgvector, JSON, a graph database or another physical
  storage product;
- require a physical schema migration where existing stable identifiers and
  records already satisfy the logical envelope;
- establish correctness, validation, causality, coupling or hidden state;
- authorize Controller action, intervention or feedback; or
- authorize Public transfer, release, DOI or deployment.
