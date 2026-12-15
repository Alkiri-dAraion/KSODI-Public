# Layer 2 — Complete Typed State Vector Z

`Z` is the shared KSODI state description for one source-attributed target
event at one declared position in its trajectory. The five Layer-1 operators
ask different observation questions. Z places their five typed answers next
to one another in a fixed order while retaining the identity, status, profile,
basis and provenance of every answer. A reader or implementation can therefore
inspect the event as one composed observation state and still return to each
coordinate and its evidence.

This composition is needed because no single operator shows how the five
observation dimensions occur together. A stable five-coordinate state object
also provides the common handoff for comparing compatible states over time,
describing signed movement with `Delta Z`, keeping coordinate-specific change
visible and constructing later, separately governed IK views. The vector form
was selected instead of an immediate scalar condensation because it preserves
which coordinate contributed which value or typed non-numeric status.

V3.51 uses `(K,S,O,D,I)` because these are the five independently defined
baseline operators of that versioned Method and their canonical reporting
order. Z composes their results; it does not claim that five dimensions are an
empirically complete or universally non-redundant description of every
domain. Their sufficiency, sensitivity and possible later extensions remain
questions that can be investigated without silently changing the released
state object.

Technically, Layer 2 assembles five already evaluated, source-attributed
Layer-1 coordinate records into one typed monadic state record. `Z` is not a
sixth score and does not merge participants:

```text
one attributable target event of A
  → K_A, S_A, O_A, D_A, I_A
  → typed record R_Z,A(k_A)
  → complete numeric Z_A(k_A) only when all five statuses are numeric
```

For V3.52, the V3.51 Z method and implementation companion are carried
forward without a formula, status or completeness change. V3.52 adds a shared
assembly/record/view lineage and a typed visual reference. The additive files
do not activate a database schema, imputation rule, TIE registry, new Z
coordinate or later KSODI layer.

Version inheritance is deliberate. Unchanged files may retain `V351` in their
names while belonging to the cumulative V3.52 release container. Their exact
earlier version marker remains visible because their content and authority did
not change.

## Active method and implementation basis

- [State Vector Z method](./KSODI_State-Vector-Z_V351.md) — controlling,
  carrier-neutral definition;
- [Z implementation companion](./KSODI_State-Vector-Z_Implementation-Companion_V351.md) —
  subordinate schemas, validation, migration, pseudocode and tests.

The V3.51 method and companion remain the controlling calculation and
implementation-orientation basis. Independent runtime conformance remains a
separate evidence question.

The V3.50 method and companion remain preserved in the repository archive as
released predecessor evidence. Their historical paths and version markers do
not become active V3.52 authority merely because the cumulative route retains
their provenance.

## Additive V3.52 companions

- [Layer 2 Z Object and Lineage Companion V3.52](./LAYER_2_Z_OBJECT_AND_LINEAGE_COMPANION_V352.md) —
  maps five exact Layer-1 applications/results into one Z assembly, typed Z
  record, derived objects and role-relative views;
- [Layer 2 Typed Visual and Lineage Reference V3.52](./LAYER_2_TYPED_VISUAL_AND_LINEAGE_REFERENCE_V352.md) —
  shows complete and incomplete typed Z records, numeric movement, categorical
  status transition and the reverse route from a displayed mark.

These companions explain and preserve the existing Method. They neither
replace nor amend the V3.51 Z formulas.

## Observation object, assembly, result and view

Layer 2 does not re-observe the native carrier and does not recalculate K, S,
O, D or I. It consumes exactly one final static result record for each
operator, all bound to the same declared target event and trajectory position:

```text
native occurrence and retained carrier
  → declared Layer-1 target event / observed unit
  → five separate operator applications
  → five typed operator-result records
  → one Z assembly application
  → one typed Z record R_Z
  → complete numeric Z only when every coordinate is numeric
  → optional partial, dynamic, window, Hangar or display objects
```

The native occurrence, target event, operator applications, coordinate
results, Z assembly, typed Z record, complete numeric vector and visual point
are related but are not the same object. Equal values or equal plotted
coordinates do not merge identities.

Antecedent, correction, uptake, revision, exposure or other relation records
remain separately typed and linked where the declared question needs them.
They are not additional Z coordinates. Equal Z values do not establish equal
histories, relation types, causal mechanisms or responses to a later
intervention.

In the future-facing TIE vocabulary, Z and its record are not the occurrence
or transient observed object they help describe. V3.52 prepares that
distinction without activating a V3.60 TIE type system or registry.

## Human reading route

Start with four distinctions:

1. A typed Z record can be valid without containing a complete numeric vector.
2. `T_Z` preserves why a coordinate is non-numeric; the binary `A_Z` mask only
   says whether a numeric value exists.
3. A partial `Z^[M]` is a named diagnostic projection, never silent completion
   of canonical Z.
4. A graph, rounded vector or short explanation is a view of the recoverable
   typed object, not a replacement for it.

The method then explains identity, complete and partial states, comparability,
`Delta Z`, `Delta2 Z`, movement norms, windows, Hangar and the transition to
IK. The companion shows how an implementation can preserve those boundaries.

## Machine and assistive reading route

Keep three linked channels distinguishable:

```text
recoverable machine-readable typed Z object
assistive-model interpretation over governed inputs, if selected
human/governance display
```

The machine object retains the five coordinate-result references, source and
trajectory identity, statuses, concrete basis instances, profiles,
transformations, full-precision values and provenance. Where OCR, embedding,
classifier or model-assisted instruments contribute an operand, their run,
version, configuration and available input identity remain on that upstream
return path. Z references the resulting typed records; it does not absorb the
instrument or turn its representation into a KSODI coordinate. An assistive
model may describe a pattern or suggest a drill-down. It may not change
status, fill a coordinate, certify meaning or create action authority. Display
rounding never changes or replaces a stored operand.

## Four representation stages

Do not use the single word “normalization” for four different operations:

```text
NATIVE_EVIDENCE
  Layer-1 carrier, target, admitted evidence and profile-native observation

METHOD_TRANSFORM
  declared operator transform/normalization and its known loss

METHOD_RESULT
  full-precision typed Layer-1 result, typed Z record, complete Z where valid,
  and separately named Z movement/norm results

DISPLAY_PROJECTION
  selection, chart mapping, colour, scaling, rounding, omission and labels
```

The normalized `[0,1]` Layer-1 coordinates are Method results handed to Z, not
chart normalization. `Drift_L1_norm` and `Drift_L2_norm` are named mathematical
Z results. A rounded label or plotted radius is a later display projection and
must never feed back into Z, Delta, norms or IK.

## Typed status and completeness

The five coordinate statuses remain:

```text
numeric
not_selected
not_observable
not_applicable
```

`T_Z` preserves all five statuses in coordinate order. `A_Z` derives only
numeric availability. A processing failure produces no valid coordinate
result and therefore no valid Z assembly record.

Complete canonical Z exists only when all five aligned coordinate records are
numeric. A valid typed but incomplete Z record remains informative. A partial
projection requires one declared fixed coordinate set `M`; it is not complete
Z and cannot silently enter canonical IK.

## Dynamics, windows and Hangar

Keep these objects separately reconstructible:

```text
Z_k
Delta Z_k
Delta2 Z_k
Delta T_Z,k
movement norms under named metrics and dimensions
one derived aggregate Z over an exact eligible member set
window identity, order, overlap, coverage, partitions and exclusions
```

`Delta Z` requires complete, comparable same-trajectory states. A transition
such as `not_observable → numeric` belongs to `Delta T_Z`; it is not numeric
movement from zero. Complete and partial norms retain their dimension and
active coordinate set.

A derived window object has its own identity and is never written back as a
participant state. `derive_then_aggregate` and `aggregate_then_derive` answer
different questions even where a linear special case produces the same
number. The V3.51 reference route uses `strict_integrity_v351`; later robust,
semantic, change-point or `PPWA-bounded` profiles remain separately named
research routes.

Hangar views preserve point identity and provenance. Complete points,
partial-mask strata and window aggregates must not be silently mixed.

## Transition to IK

A later residualization profile would create a separately tagged Z from
operator records evaluated over that residual evidence object. It would not
replace the raw-view Z, mix raw and residual coordinates, or obtain a residual
state by subtracting two Z vectors after evaluation. The required
transformation and compatibility contract remains Future Work; the V3.51 Z
construction is unchanged.

Complete typed Z remains the return object for the jointly reviewed V3.51 IK
views:

```text
complete typed Z
  ├── IK_w
  ├── IK_M2
  ├── IK_ref
  └── AxisDev_ref
```

Layer 3 controls the formulas and interpretation. No scalar, magnitude,
deviation or visualization replaces Z. Reduced projections require separately
named profiles.

The Layer-3 [typed record matrix and retention reference](../Layer-3_KSODI-Monadic-Interaction-Coherence-IK_V352/LAYER_3_TYPED_RECORD_MATRIX_AND_RETENTION_REFERENCE_V352.md)
shows one additive table-shaped view over several exact typed Z records. The
view does not change Z completeness, convert typed non-results to zero or
authorize source remeasurement after the native carrier is unavailable.

## Governing public anchors

- [Layer-1 entry and additive lineage seam](../Layer-1_KSODI-Operators_V352/README.md)
- [Layer-1 measurement-basis discipline](../Layer-1_KSODI-Operators_V352/LAYER_1_MEASUREMENT_BASIS_AND_REFERENCE_DISCIPLINE_V351.md)
- [State Vector Z method](./KSODI_State-Vector-Z_V351.md)
- [Z implementation companion](./KSODI_State-Vector-Z_Implementation-Companion_V351.md)
- [Observation Data and Lineage Model V3.52](../../KSODI-Observation-Data-and-Lineage-Model_V352.md)

## Release boundary

The controlling Method and implementation companion remain V3.51 artifacts
carried into the cumulative V3.52 container. The additive V3.52 companions
provide reader and reconstruction precision. This package does not establish
independent runtime conformance, approve a product architecture, activate a
later layer or authorize an intervention. The fixed V3.51 tag, GitHub Release
and DOI remain predecessor publication evidence; V3.52 selection, tag,
GitHub Release and DOI remain separate human decisions.
