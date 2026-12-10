# KSODI Observation Data and Lineage Model — V3.52 Direction

- **Version boundary:** no amendment of the fixed v3.51 formulas, profiles,
  gates or result vocabularies.
- **Implementation boundary:** logical model only; no required database
  technology or physical schema.
- **Research boundary:** bounded public introduction to the actively refined
  V3.60 TIE direction.

## 1. The question before the visualization

The primary question is not which chart KSODI should draw. It is:

> Which state of which observed object, at which resolution, under which
> question, profile and evidence boundary, is being calculated or displayed?

This question comes before storage, dashboards and visual style. A scalar,
vector, point, curve, graph or explanation is useful only if a reader can
reconstruct what it represents and where its evidence came from.

V3.52 therefore treats visualization as an explanatory and navigational
add-on. The core is a reconstructible observation route from the native
occurrence or carrier through admitted evidence, method applications and
results to a bounded human-facing view.

The first worked examples may use linguistic contributions available in text
form. That is an example scope, not a restriction of KSODI to text, LLMs or one
application domain.

### Semantic space as a bounded reconstruction analogy

The phrase *semantic space* is useful here only when its boundary is explicit.
It can help a reader picture several possible references, question-relative
target regions and reconstruction routes becoming more or less supportable as
new attributable contributions arrive. It does not name one universal
Euclidean language space, reveal a participant's inner state or turn visual
distance into a KSODI measurement.

Consider a nightclub called `Werkstatt`, where a craftsperson is working with a
physical hammer. Two people may each say **“Hammer!”**: one occurrence may
refer to the tool, while another may use the German colloquial expression of
admiration. OCR may correctly extract the token while leaving the occurrence,
referent, entity role and utterance function open. A later contribution such
as “I mean the tool” can support a new reference assignment or revision. It
does not, by itself, prove whether the earlier utterance was a request, warning
or another speech act. That later evidence does not change the earlier
occurrence, prove what every participant previously meant or become available
at the earlier evidence cutoff.

An explanatory image may therefore show time-directed paths through several
possible target regions. Such paths are reconstructions from declared
evidence, not recovered hidden mental trajectories. A meeting, overlap or
common endpoint in the image represents at most a supported relation under a
declared bridge or comparison rule. It does not merge sources or prove
identical meaning. Likewise, a detour can reflect clarification or repair
rather than error, and equal-looking endpoints can retain different evidence,
paths and correction histories.

For implementation and governance, the required object is not the drawing
itself but its return path:

```text
visible sign or carrier
  -> attributable occurrence and declared observed unit
  -> evidence available at the cutoff
  -> proposed, admitted or explicitly open reference assignment
  -> separately declared method application and its applicable typed result
  -> later view with declared simplification and loss
```

Embeddings, graphs or model-assisted interpretations may support a separately
declared instrument step. Their coordinates and similarities belong to that
instrument and version. They do not automatically identify semantic entities,
settle intention or become KSODI operators. Deterministic checks can preserve
types, exact comparisons and provenance, but repeated deterministic processing
does not validate a mistaken semantic assignment.

The planned V3.52 target-space visual should illustrate these distinctions.
The textual identity, cutoff and provenance contract remains controlling if a
visual simplifies or omits them.

The separately prepared
**[Hammer two-occurrence explanation](./KSODI-Standard-Eval/STANDARD_EVAL_HAMMER_TWO_OCCURRENCES_V352.md)**
provides one bounded implementation of this route: matching word forms remain
distinct attributable occurrences; sender-side, receiver-side and Observer
questions remain distinct; later explicit reports support reference relations
without rewriting the earlier records. The link becomes valid only when both
files are mounted together in the reviewed Public package. Their Public
placement remains subject to the same separate human review.

## 2. Why the observed object is easy to miss

Interaction happens in time. A contribution, signal, movement or other event
occurs once at a particular position. After that moment, an Observer may retain
a trace, carrier or record, but cannot return to the original occurrence as if
using a time machine.

```text
occurrence at t1
    -> observable trace under declared conditions
    -> capture and persistent record
    -> later calculation or reconstruction at t2
```

The reconstruction at `t2` is not the occurrence at `t1`. Storage preserves a
versioned representation of what was captured under stated conditions. It does
not preserve the past event itself.

### Planned explanatory visual: KSODI is not a time machine

A later V3.52 visual companion will make this temporal boundary easier to see.
It should distinguish the one-time occurrence, the trace available under the
then-current observation conditions, the persistent record and a later
reconstruction. It must also show that later knowledge can change an
assessment without travelling back in time or changing what was observable at
the earlier evidence cutoff.

Until that visual has been separately designed and reviewed, the textual
identity and provenance distinctions in this document control. The visual may
explain the route; it must not turn reconstruction into direct observation or
imply lossless recovery of a past event.

This temporal problem is not unique to KSODI. As a bounded sociological point
of contact, Niklas Luhmann treated communication as an event-like operation
whose connectivity matters for subsequent communication. His work is a
comparator for the problem of temporal events and observation, not a source of
KSODI operators or formulas. See the public [Niklas Luhmann Archive](https://niklas-luhmann-archiv.de/bestand/manuskripte/manuskript/MS_2508_0036)
and its material on [communication events and their relational ordering](https://niklas-luhmann-archiv.de/assets/texts/projekt/luhmann_2014_AJ2_Ebenen_der_Systembildung_Ebenendifferenzierung.pdf).

### 2.1 Why this object question became explicit late

KSODI first made the observation dimensions, the assembled state, monadic
coherence and relational eligibility distinguishable. In a simple one-message
example, the message, observed unit, event and stored row can appear to be the
same object. That useful simplification can conceal the identity problem.

The distinction becomes unavoidable when any of the following occurs:

- equal visible content appears at different times or trajectory positions;
- one carrier contains several possible observation units;
- a gate excludes an otherwise available object from a later calculation;
- Micro and Macro views use different units or aggregation boundaries;
- an unknown object is detected before it can be classified;
- OCR creates fields, tokens or entity candidates from one document revision;
- a later reconstruction uses records that were not available at occurrence
  time;
- or one result is rendered through several human and machine views.

The issue was therefore not absent from earlier provenance, event, trajectory,
window and Hangar work. V3.52 makes it explicit because normalization and
visualization cannot be made reconstructible unless the calculated or displayed
object is named first. V3.60 is the reserved line for the fuller object,
lifecycle and relational formalization.

## 3. The minimum identity separations

The logical model keeps these objects distinguishable:

```text
occurrence
!= carrier or artifact
!= observed unit
!= admitted evidence segment
!= transient observation unit
!= persistent record
!= method application
!= method result
!= reconstruction or assessment
!= human-facing view
```

The ordinary simple case may place several of these objects close together.
One message may correspond to one event, one observed unit and one stored
record. That convenience does not make the identities universally equivalent.

Equal visible content also does not establish equal event identity:

```text
same text or bytes
!= same occurrence time
!= same source or trajectory position
!= same workspace relation
!= same observation question or profile
!= same observation object
```

A repeated contribution may therefore be a new observation event even when
its visible content is unchanged.

## 4. Bounded introduction to TIE

The actively refined V3.60 direction uses `TIE` for a Transient Interaction
Element.

> V3.60 will investigate TIE within relational observation as an identity-
> distinct, time-bound, question-, profile- and provenance-bound observation
> unit of a distinguishable contribution or event instance.

In plain language, a TIE is the one-time, time- and position-bound observation
unit of a distinguishable occurrence in the declared workspace. It is not the
persistent record that may later describe that occurrence. `Interaction` here
does not require human dialogue, conscious reciprocity or successful uptake.
A signal, document event, OCR finding or still-unknown object may enter an
observable relation to the workspace without thereby acquiring known meaning,
intention or entity identity.

Interaction, influence or communicative relevance may also exist without being
recognised by the current Observer or resolved by the current instrument. A
TIE is formed for this observation route only when the occurrence, trace or
effect reaches the declared workspace and becomes distinguishable under the
declared question, profile, instrument and evidence boundary. The absence of
an observed TIE therefore does not prove the absence of interaction. It may
instead expose missing access, inadequate resolution, an unsuitable
instrument, an unnoticed object or an evidence cutoff outside the occurrence.

`Unnoticed` remains deliberately non-intentional at this boundary. A trace may
have disappeared into noise, fallen outside attention or resolution, arrived
through an ordinary mistake, or have been concealed deliberately. These are
different later explanations. Non-detection alone establishes none of them;
any assessment of deliberate concealment, hostile introduction or intention
requires its own evidence, role, question and cutoff.

The TIE itself is transient. When it is captured, a persistent versioned record
may preserve its observable properties, boundaries and provenance. The record
does not make the occurrence persistent and does not become identical to a
later calculation or view.

`Identity-distinct` does not mean semantically novel. Repeated equal content
may form different TIEs when occurrence, time, source position, workspace
relation or trajectory position differs.

This public outlook explains the research object and development direction. It
does not activate TIE as a V3.52 operand, add a score, require a registry or
database schema, or replace the released v3.51 event and trajectory contracts.
The complete machine-readable TIE, lifecycle, corridor, Bridge and R-family
work remains reserved for the actively refined V3.60 series.

## 5. Logical observation and lineage map

```mermaid
flowchart TD
    Q[Question, purpose, profile and evidence boundary]
    O[Occurrence or native source object]
    C[Carrier, artifact and exact revision]
    U[Declared observed unit and resolution]
    E[Admitted evidence, exclusions and coverage]
    L1[K / S / O / D / I applications and results]
    Z[Typed Z assembly and Z record]
    IK[Monadic IK projections]
    DZ[Source-local Delta Z and trajectories]
    R0[R_0 application, result and gate state]
    DIK[Comparable paired Delta IK_w]
    IKR[IK_rel application or typed non-result]
    MR[Rich machine-readable records]
    V[Role- and question-specific views]

    Q --> U
    O --> C
    C --> U
    U --> E
    Q --> E
    E --> L1
    L1 --> Z
    Z --> IK
    Z --> DZ
    DZ --> R0
    IK --> DIK
    R0 --> IKR
    DIK --> IKR
    L1 --> MR
    Z --> MR
    IK --> MR
    R0 --> MR
    IKR --> MR
    MR --> V
```

This diagram is not one mandatory execution pipeline. In particular, `R_0` is
calculated from its declared source-local movement operands, not from IK.
Current primary `IK_rel` requires both its exact compatible open `R_0` handoff
and the declared paired projected movement operands.

## 6. Where the data comes from

| Data class | Examples | Primary origin | Claim boundary |
| --- | --- | --- | --- |
| declared investigation contract | question, purpose, object resolution, profile, threshold, evidence cutoff | human or governed configuration | declaration is not observation or validation |
| native source data | document bytes, image, audio, event, message, movement | source system, carrier or domain occurrence | source presence is not successful observation |
| identity and locator data | source, entity, event, trajectory, revision, region, span, timestamp | source metadata plus declared identification procedure | identity may remain unresolved |
| admitted evidence | selected segments, exclusions, coverage, missingness | Observer admission and transformation route | selection changes the evidence set, not the past occurrence |
| instrument observations | detector findings, OCR output, extracted relations, confidence or typed failure | versioned instrument | instrument output is not automatically a KSODI result |
| method results | K/S/O/D/I, typed Z, IK, `R_0`, `IK_rel` or non-result | versioned KSODI method application | result is bounded by its exact operands and profile |
| reconstructed or proposed relations | compatible history, candidate relation, later attribution | separately identified Analyst or research process | reconstruction is not direct observation or hidden-state access |
| lifecycle and registry data | captured, registered, set aside, archived, sanitized | governed workflow or registry process | workflow status is not a Method Layer |
| display data | rounded label, heatmap cell, point, curve, explanation | declared projection of richer records | a view is not a new measurement |

## 7. Minimum logical record envelope

A physical implementation may use relational tables, documents, graphs,
object storage or another architecture. The technology may vary; the required
distinctions must remain reconstructible.

```text
object_family
occurrence_id and occurrence_time
source_entity_id or explicit unresolved status
carrier_id, locator and exact revision
observed_unit_id and object_resolution
question_id, purpose and evidence_cutoff
profile_id, schema_version and instrument_version
admitted_evidence_refs, exclusions and coverage
application_id and result_id
typed status and full-precision value where numeric
transform identity, parameters and known loss
derived_from and reverse provenance links
record_id and revision_id
display_projection_id and presentation loss
```

Not every object uses every field. Missing, unknown, not observable, not
applicable, excluded and processing failure must not collapse into one blank,
generic `NULL` or numeric zero.

## 8. Layer-specific observation questions

| Layer or object | Reader question | Required return path |
| --- | --- | --- |
| K/S/O/D/I | Which declared unit is this operator observing under which basis and profile? | target event or observed unit, admitted evidence and operator application |
| typed Z | Which exact five typed operator records are assembled for one source-attributed event? | every coordinate result, status, profile and basis |
| IK | Which bounded projection of which exact Z object is shown, and what does the projection lose? | complete labelled Z, projection profile and full-precision result |
| `R_0` | Which exact paired or grouped movement objects were tested for eligibility? | complete source-local movements, norm profile, threshold, status and exclusion reason |
| `IK_rel` | Which eligible dyadic projected movements were compared after which exact gate handoff? | paired operands, gate result, component/epsilon profile and typed non-result where excluded |
| view | Which richer records and transformations produced this mark? | full-precision result, operands, profiles, evidence and known display loss |

## 9. OCR example: field, entity, event or relation?

OCR makes the object-resolution problem visible. An image or scanned page is a
carrier. OCR produces a versioned text projection and possibly regions, tokens,
symbols, fields or confidence values. None of these automatically identifies
the domain object that KSODI should observe.

Possible observation objects include:

- the complete document or page;
- one image region or layout block;
- one declared form field and its value;
- one symbol, word, sentence or contribution;
- one named or inferred domain entity;
- one entity mention rather than the entity itself;
- one relation claim between distinguishable entities;
- one correction or change between document revisions.

The profile must declare which object is intended. OCR extraction is an
instrument transformation with its own version, parameters, confidence,
failures and information loss. It does not by itself create a verified entity,
relation, TIE or KSODI result.

## 10. Entity and relational-object boundary

An entity is a distinguishable source, participant, domain object or other
identity retained across the declared scope. A field is a schema-bound slot or
region and is not automatically an entity. An entity mention is evidence about
an entity and does not automatically establish identity.

The phrase *relational entity* is potentially ambiguous. Prefer a more precise
type where possible:

```text
entity
relation record
relational observation object
dyadic pairing object
n-adic constellation object
derived relational result
```

A relation connects distinguishable operands under a declared relation type,
question and evidence boundary. It does not merge those operands into one
entity merely because a graph or database represents the relation as an
addressable object.

## 11. Neural-network-specific questions

The basal identity and temporality problem is not specific to neural networks.
It also appears in documents, administration, sensor streams, human
interaction, animal or collective movement and technical event systems.

Neural networks add specific observation problems: hidden states, contextual
representations, stochastic or infrastructure-dependent runs, embeddings and
many-to-one projections may produce equal visible outputs from distinguishable
routes. These require model- and instrument-specific profiles; they do not
define the domain-neutral TIE core.

As a bounded external comparator, Stanford Hazy Research's 2026 *Plato's Key*
reports that a closed-form rotation plus global scale enabled partial factual-
recall transfer between tested LLM representation spaces. The authors also
show that geometric similarity alone did not guarantee functional transfer.
This is relevant to later mapping, Bridge, projection-loss and privacy
questions, but it neither validates TIE nor establishes a universal semantic
space, shared meaning or merged model identity. See [Plato's Key](https://hazyresearch.stanford.edu/blog/2026-11-25-platos-key).

## 12. Consequence for the Hangar

The Hangar should not be read as a container holding past interaction events
themselves. It is an Observer-side retained working and comparison space for
records, artifacts, trajectories, distributions and derived views whose
identities and provenance remain recoverable.

This distinction sharpens the existing Hangar boundary:

```text
transient occurrence or TIE
    -> persistent record or artifact where captured
    -> admitted Hangar material
    -> declared Slice, comparison or view
```

Unknown, not-yet-observed, captured, registered, excluded and archived objects
remain distinguishable. A later discovery or reconstruction does not rewrite
what was available to the Observer at an earlier evidence cutoff.

## 13. Human and machine views

The richest admissible and purpose-required machine record is the working
basis. Human-readable views may deliberately simplify it, but must state or
preserve:

- the represented object and resolution;
- profile, window and evidence boundary;
- typed status, coverage and exclusions;
- projection, rounding or aggregation policy;
- known information loss; and
- the governed route back to richer records and evidence.

Projection equality does not establish source-object equality. A dashboard is
not a substitute truth, and a visualization cannot recover evidence that was
discarded before the view was created.

## 14. Version and authority boundary

This document:

- does not change a released v3.51 formula, threshold, profile or gate;
- does not activate TIE as a V3.52 Method operand;
- does not prescribe PostgreSQL, a vector database, a graph database or any
  other physical storage technology;
- does not define a universal OCR, document, entity or relation ontology;
- does not claim access to hidden human or machine states;
- does not turn a reconstruction, model interpretation or visual proximity
  into observed fact; and
- does not authorize a Controller, intervention or domain decision.

It provides a public, corrigible bridge between the released observation
layers, implementation requirements, V3.52 reader/visual work and the later
V3.60 TIE and relational research direction.
