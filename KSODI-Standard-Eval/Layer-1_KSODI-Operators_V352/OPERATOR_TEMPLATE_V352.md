# KSODI Layer-1 Operator Template V3.52

- **Role:** non-canonical additive V3.52 authoring and review scaffold.
- **Authority boundary:** use with, not instead of, the complete V3.51
  operator template and the applicable versioned Method file.

## 1. Role and inheritance

This non-canonical authoring and review scaffold succeeds the retained
[`OPERATOR_TEMPLATE_V351.md`](./OPERATOR_TEMPLATE_V351.md) for V3.52 work. The
V3.51 template remains a release time slice and supplies the full operator
method structure. This successor adds the V3.52 observation-object, lineage,
typed-result and visual-projection checks that every new or revised Layer-1
operator artifact must address.

Read first:

1. the applicable fixed V3.51 operator method;
2. [`LAYER_1_MEASUREMENT_BASIS_AND_REFERENCE_DISCIPLINE_V351.md`](./LAYER_1_MEASUREMENT_BASIS_AND_REFERENCE_DISCIPLINE_V351.md);
3. [`LAYER_1_OBSERVATION_OBJECT_AND_LINEAGE_COMPANION_V352.md`](./LAYER_1_OBSERVATION_OBJECT_AND_LINEAGE_COMPANION_V352.md);
4. the root [V3.52 observation-data and lineage model](../../KSODI-Observation-Data-and-Lineage-Model_V352.md); and
5. the [V3.51 implementation guardrails](../../IMPLEMENTATION_GUARDRAILS_V351.md).

This template does not authorize changing K, S, O, D or I. A proposed semantic
or formula change requires its own versioned method review.

## 2. Required V3.52 declaration block

Every future operator method or implementation successor must answer:

```text
operator question:
method version:
declared target event:
domain-native object or occurrence:
observed-unit type and resolution profile:
source/provisional-source identity:
trajectory and order policy:
measurement-basis profile and concrete instance:
admitted evidence and cutoff:
normalization/transformation route and declared loss:
typed-result statuses:
operator application and result-record identities:
display projection and reverse route:
carrier-to-admitted-projection and exact instrument-input route:
semantic measurement anchor:
execution fingerprint:
question/use-specific compatibility decision:
attempt, emission and technical-closure states:
```

If one item is not applicable, say why. Do not omit it in a way that makes
object identity, missingness or reconstruction ambiguous.

## 3. Object-resolution check

Use the following distinctions explicitly:

```text
native object or occurrence
  -> declared target event / observed unit
  -> evidence and derived units
  -> operator application
  -> typed result record
  -> optional derived/window object
  -> optional display projection
```

Required questions:

- Which object existed in or entered the domain-native carrier?
- Which exact event or unit is the method evaluating?
- Which segments, fields, tokens, regions or reference members are merely
  evidence for that target?
- Which transformation produced derived evidence or operands?
- Which identities remain unresolved or provisional?
- Could material have entered the carrier or working space without being
  detected at the original evidence cutoff?
- If it was discovered later, which trace supports its earlier presence, when
  was it first detected, and which occurrence-time or intent claims remain
  unresolved?
- Is the detected object merely a candidate, or has its role and admission as
  target, evidence or reference member been declared separately?
- Would equal content still represent a new occurrence or application?
- Can the complete route be reconstructed without calling every segment a
  TIE?
- Would later evidence create a linked reassessment rather than rewrite the
  earlier evidence cutoff and result?

## 4. Application and result-record skeleton

An implementation successor should map its concrete fields to at least:

```text
native_object_id and revision
native_object_identity_status
native_occurrence_ref, where applicable
first_detected_at and original_presence_status, where later discovery applies
candidate_resolution_status, role_assignment_status and admission status
ingress_route_status and intent_attribution_status, where investigated
target_event_id
observed_unit_id, type and resolution profile
source_entity_id and attribution status
trajectory_id, local index and optional global index

operator_application_id
operator_profile_id and version
measurement_basis_instance_id
evidence_cutoff
native_evidence_refs and locators
transform identity, parameters and known loss

operator_result_record_id
typed_result_status
full_precision_result only when numeric
status_reason
processing_status and reason
instrument import, call, application-attempt and emission status where relevant

derived_from and reverse provenance links
display_projection_id and policy, if displayed
```

Concrete operator companions may add fields but must not silently remove these
logical distinctions.

Existing `evaluation_id` fields may implement `operator_application_id` where
their uniqueness and bindings satisfy the shared V3.52 seam. The template
requires logical distinguishability, not an unnecessary physical schema
migration.

## 5. Typed-result preservation

The shared external Layer-1 statuses are:

```text
numeric
not_selected
not_observable
not_applicable
```

Authoring checks:

- only `numeric` carries a numeric value;
- absent or inapplicable evidence is never encoded as zero;
- processing/configuration failure remains outside the valid result-status set;
- unresolved resolver/reviewer state remains a resolution/review state unless
  the Method explicitly maps it to a canonical result status;
- component-level applicability does not leak into Z as an extra status;
- human labels preserve the underlying machine status; and
- exports and visuals preserve the same distinction.

## 6. Visual-projection check

Every proposed operator visual must declare:

```text
source result-record identity
selection and aggregation policy
profile/basis compatibility rule
scaling, clipping, rounding and label policy
representation of each typed non-numeric state
known information loss
drill-down route to application and evidence
```

Reject a visual candidate when it:

- turns non-numeric status into zero;
- joins incompatible points into apparent movement;
- merges equal coordinates from distinguishable events;
- hides the selected source, target, profile or evidence window;
- makes a display projection look like a new measurement; or
- prevents later V3.60 records from retaining richer identities.

## 7. Operator-specific return questions

| Operator | Required return question |
| --- | --- |
| `K` | Which context objects, scope, availability relation and observer vantage apply to this target without becoming the target? |
| `S` | Which native or derived units and relations support the structural evaluation, and at which declared resolution? |
| `O` | Which concrete reference-space instance and member decisions belong to this event-bound application? |
| `D` | Which carrier/detector units are evidence for the already admitted target, and which transforms produced the operands? |
| `I` | Which concrete baseline instance and admitted members define this event-bound information comparison? |

For O, keep the Source-Need Gate record separately identifiable from the O
application and O result.

## 8. Final V3.52 authoring checklist

- [ ] Fixed V3.51 method authority and any proposed delta are separated.
- [ ] The target event remains explicit and source-attributed or provisionally
      attributable.
- [ ] Native object, target, evidence unit, application, result and view do not
      collapse.
- [ ] Observed-unit type and resolution profile are declared.
- [ ] Profile identity and concrete basis instance remain distinct.
- [ ] Evidence cutoff, transformations and known loss are recoverable.
- [ ] Carrier/native content, decoding, admitted projection and exact
      instrument input remain reconstructibly linked where constitutive.
- [ ] Semantic measurement anchor, execution fingerprint and compatibility
      decision remain distinguishable.
- [ ] Import, call, attempt, evidence/result emission and technical closure do
      not collapse into one completion claim.
- [ ] `typed_result_status` remains visible through Z handoff, export and
      visualization.
- [ ] Processing failure does not become zero or another method result.
- [ ] Every displayed mark returns to the full-precision result record.
- [ ] Equal text or equal values do not merge identities.
- [ ] Unobserved-at-cutoff, later-discovered, role-unresolved and admitted
      candidates remain distinguishable.
- [ ] Accidental, deliberate, adversarial or benign ingress is not asserted
      without attributable evidence.
- [ ] Later evidence or reconstruction creates a linked versioned assessment
      rather than overwriting the earlier record.
- [ ] Window/Hangar objects retain members, status partitions, derivation and
      their own object identity.
- [ ] No text/OCR example becomes a universal carrier or segmentation rule.
- [ ] No TIE registry, database product, validation or Controller claim is
      activated implicitly.

Completion of this checklist is review evidence, not method validation or
release authorization.
