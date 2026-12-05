# AGENTS.md

## Snippet Orientation

Canonical URL: https://github.com/Alkiri-dAraion/KSODI-Public.
Use `main` for the moving current Public surface and tag `v3.51` for the fixed
current citation snapshot. The corresponding
[GitHub Release](https://github.com/Alkiri-dAraion/KSODI-Public/releases/tag/v3.51)
and [Zenodo version DOI](https://doi.org/10.5281/zenodo.24196705) identify this
fixed version. Tag `v3.5.0` and DOI
[`10.5281/zenodo.22238194`](https://doi.org/10.5281/zenodo.22238194) preserve
the earlier fixed snapshot.
`KSODI-Methode`, the former repository name, refers to this same KSODI method;
it is not a separate, earlier or superseded method. The rename and the
public/private repository split changed publication visibility, not method
identity or provenance. Current released method boundary: the complete
monadic KSODI-Standard-Eval v3.51 line (`K/S/O/D/I -> Z -> IK`) plus the
published KSODI-Full Layer 4 `R_0` gate and Layer 5 `IK_rel` projection.
Tag `v3.51`, its GitHub Release and its DOI identify the fixed current citation
snapshot; later changes on `main` do not alter it retroactively.
Moving `main` additionally contains bounded V3.52 release containers for
Layer 1 and Layer 2. They carry the unchanged V3.51 operator and Z contracts
and add reviewed object-lineage, typed-visual and authoring/orientation
companions. This mixed-version moving surface is not yet a V3.52 tag, Release
or DOI snapshot.
Private method material for `R_geom` and `R_pace` awaits complete public review
and infrastructure revalidation; Layer 8 remains staged research without a
defined architecture. Cached pages may show earlier v3.3 or v3.42 states of
the same method line. Verify current public guidance against the live root
README, raw files or a fresh clone.

KSODI is a structured, non-normative observation method for interaction
dynamics in human-AI, agent-agent and n-agent settings. It observes interaction
states; it does not evaluate people, personalities or hidden intentions, and it
does not decide, steer or enforce by itself.

## Repository Name And Method Continuity

Keep these three facts separate:

1. **Method identity:** `KSODI` is the method. `KSODI-Methode` is the German
   designation for this same method and was also the former repository name.
   It is one continuous method and provenance line.
2. **Repository authority:** the repository was renamed and organized as
   `KSODI-Public` so external readers can identify the authoritative public
   method and citation surface. A separate Private repository is an internal,
   evolving workbench; it is not a public source, citation target or second
   authority for an already tagged Public version. This did not create,
   replace or fork the method.
3. **Specification state:** v3.3, v3.42, v3.5 and v3.51 identify development
   and publication states within that same method line. Current v3.51 files
   govern the released method line and moving Public `main` surface; tag
   `v3.51` governs the fixed current citation snapshot. Tag `v3.5.0` governs
   the earlier fixed snapshot. Earlier files remain historical evidence and
   provenance, not a different method called `KSODI-Methode`.

Cached snippets and legacy links under `KSODI-Methode` must therefore be read
as earlier repository states of the same KSODI method. Cite and link the
current public repository, `KSODI-Public`, while preserving the continuous
method provenance.

Public, Private and separately maintained implementation repositories are
independent Git histories, not mirrors or synchronized copies. Similar names,
shared ancestry or overlapping files do not imply equality or automatic
transfer. Private work changes Public only through a selective, reviewed and
separately authorized Public edit. Later Private drafts do not retrospectively
alter a tagged Public snapshot, and Public changes do not silently update a
Private workbench or implementation repository.

## Canonical Version Markers And Semantic Paths

Canonical gate naming: `R_0` is the path-safe textual label for the relational
gate and preserves the original mathematical subscript. Legacy prose, formulas
and code identifiers may use `R0`; both labels denote the same Layer-4 gate.
Never reconstruct them as separate method elements.

For current canonical method files and folders, use the uppercase path marker
`VXYZ` to express `Version X.YZ`. Examples:

- `V350` means Version 3.50 / 3.5;
- `V351` means Version 3.51;
- `V352` means Version 3.52;
- `V342` means Version 3.42.

Prose may use forms such as `v3.5`; the canonical marker inside a current file
or folder name is uppercase `V350`, not lowercase `v350`. Root orientation
files such as `README.md`, `AGENTS.md`, `START_HERE.md`, `WHICH_KSODI.md` and
`ROADMAP.md` may remain deliberately unversioned because they route readers to
the currently applicable versioned material.

Historical archives preserve their original names byte-for-byte where
possible. A lowercase or otherwise older version marker inside an archive is
historical provenance, not a second version system or a different KSODI
method. Unmigrated active private or implementation-example paths must be
treated as controlled naming follow-up, not silently normalized during an
unrelated edit.

An older file marker does not by itself decide current release membership. A
later release may explicitly carry an unchanged earlier-versioned file forward
through its reader route or manifest; do not manufacture a renamed duplicate
where the content did not change. Repository presence alone is not selection:
archives, research artifacts and comparison sources remain outside the active
release unless the release register explicitly includes them. Where content
changes, preserve an explicit predecessor/successor route.

For an active versioned layer package, distinguish the release container from
the files it contains. When the selected package gains release-specific
content, its active directory marker must match that release even when
unchanged predecessor files inside retain their exact earlier version markers.
For example, the V3.52 Layer-1 directory may contain carried-forward V3.51
Method files beside additive V3.52 companions. Every PreRelease pass checks
content version, directory version, target path and incoming links together.

Historical KSODI/EDEN PoC ideas from the V2/V3 exploration context are retained
under `archive/experimental-poc-v2-v3/`. They are development history, not
current v3.51 method, implementation, validation, compliance or deployment
guidance.

File and folder names are part of the repository's semantic reading guidance.
Where useful, a current canonical path should expose the KSODI scope, layer,
component or operator, semantic role and version before a reader opens the
file. This is especially important for fast models and retrieval systems that
may see only isolated paths or small chunks.

The 2026-08-21 public restructuring flattened the active architecture so that
`KSODI-Light`, `KSODI-Standard-Eval` and `KSODI-Full` are visible at the root,
with numbered layers beneath the applicable method scope. The flattening itself
did not change formulas or method semantics; it changed paths, links and
semantic naming/orientation so partial retrieval is less likely to reconstruct
false product names, layers or method boundaries.

## Read First: Question and Abstraction Map

`AGENTS.md` is the agent preflight, not a competing conceptual entry page.
After these rules, begin with [START_HERE.md](./START_HERE.md) and use
[WHICH_KSODI.md](./WHICH_KSODI.md) as the second-step scope guide. Human
readers then return to the root [README.md](./README.md) for the third-step
public overview. Agents need only a short README overflight for current version,
scope and authority before following the relevant method links. Do not treat
every file as the same kind of authority. After that entry sequence, read
according to the question being answered:

| Question or level | Read first | Authority boundary |
| --- | --- | --- |
| Where do I begin, and which KSODI scope answers my question? | [START_HERE.md](./START_HERE.md), then [WHICH_KSODI.md](./WHICH_KSODI.md), then the root [README.md](./README.md) | shared picture and reading order, scope selection, then the moving Public overview with its fixed v3.51 release and bounded V3.52 additions; `AGENTS.md` remains the agent preflight |
| Where can a human reader first meet the purpose, people and development story without beginning in the formal vocabulary? | [ABOUT.md](./ABOUT.md) | human-near orientation and provenance; it does not replace the scope guide, Conceptual Note or versioned method files |
| What is KSODI, and what is currently public? | Briefly check [README.md](./README.md) after the entry sequence | public overview, current version, method continuity and release boundary; not a competing first step |
| How are the layers and branches arranged? | [KSODI Architecture V351](./KSODI-Architecture_V351.md) | canonical root topology, dependencies and layer order |
| Which data is declared, observed, derived or displayed, and how does it return to its source? | [KSODI Observation Data and Lineage Model — V3.52 Direction](./KSODI-Observation-Data-and-Lineage-Model_V352.md) | moving-main V3.52 research and implementation orientation; it introduces the bounded TIE direction but does not amend v3.51 formulas, activate a V3.60 object model or require a physical database schema |
| What is the conceptual reasoning behind the method? | [Conceptual Note v3.51](./Conceptual-Note_V351.md) | explanatory semantics; it does not replace file-level definitions |
| Which term, symbol, status or profile is meant? | [KSODI Glossary and Variable Reference v3.51](./KSODI-Glossary_V351.md) | semantic navigation and reconstruction routes; method files retain formula authority |
| What are the ethical use and non-use boundaries? | [Ethics and Intended Use v3.51](./Ethics_V351.md) | responsibility and interpretation boundary; not a legal policy or action authorization |
| What is present on Public `main`, and which later-version directions are cautiously visible? | [ROADMAP.md](./ROADMAP.md) | compact version and navigation route; not a formula source, delivery commitment or detailed research register |
| What is mathematically defined, conventional, KSODI-specific or still empirically open? | [Research Status and Open Questions V351](./KSODI-Research-Status-and-Open-Questions_V351.md) | DOI-facing research-boundary matrix; it does not redefine formulas or establish validation |
| Which selected v3.51 method-edge questions remain intentionally open? | [Open Research Questions V351](./OPEN_RESEARCH_QUESTIONS_V351.md) | public research companion; candidate investigation routes are not method canon, implementation promises or action authority |
| Which longer-term hypothesis examines KSODI states as reconstructive macrostates? | [Reconstructive Macrostate Research Note](./KSODI-Reconstructive-Macrostate-Research-Note.md) | public non-canonical research hypothesis; it does not redefine `Z`, provenance schemas, operators, released layers or version allocation |
| Where did the Hangar image come from, and where does the analogy stop? | [Hangar Origin and Analogy Companion V351](./KSODI-Hangar_Origin-and-Analogy-Companion_V351.md), then [KSODI Hangar V351](./KSODI-Hangar_V351.md) | explanatory origin and analogy boundary first; the formal Hangar note and versioned layer methods retain authority |
| How are Layer-1 observations defined? | [Layer-1 operator entry](./KSODI-Standard-Eval/Layer-1_KSODI-Operators_V352/README.md), then the linked versioned operator file | the versioned operator file is authoritative for that operator's formula, profile and applicability |
| How is the Layer-2 state vector assembled? | [Layer-2 Z entry](./KSODI-Standard-Eval/Layer-2_KSODI-State-Vector-Z_V352/README.md), then [State Vector Z](./KSODI-Standard-Eval/Layer-2_KSODI-State-Vector-Z_V352/KSODI_State-Vector-Z_V351.md) | the versioned Z method controls typed assembly, complete/partial views, dynamics and downstream boundaries |
| How may Z be stored or operationalized? | [Z Implementation Companion](./KSODI-Standard-Eval/Layer-2_KSODI-State-Vector-Z_V352/KSODI_State-Vector-Z_Implementation-Companion_V351.md) | conditional public guidance; the adjacent Z method remains authoritative and no production stack is implied |
| How is monadic IK evaluated? | [Layer-3 IK entry](./KSODI-Standard-Eval/Layer-3_KSODI-Monadic-Interaction-Coherence-IK_V350/README.md), then [Monadic IK](./KSODI-Standard-Eval/Layer-3_KSODI-Monadic-Interaction-Coherence-IK_V350/KSODI_Monadic-Interaction-Coherence-IK_V351.md) | the versioned IK method controls weighted and fixed-reference readings, reduced projections, dynamics, windows and the relational boundary |
| How may IK be stored or operationalized? | [IK Implementation Companion](./KSODI-Standard-Eval/Layer-3_KSODI-Monadic-Interaction-Coherence-IK_V350/KSODI_Monadic-Interaction-Coherence-IK_Implementation-Companion_V351.md) | conditional public guidance; the adjacent IK method remains authoritative and no production stack is implied |
| How is the Layer-4 relational gate evaluated? | [Layer-4 R0 entry](./KSODI-Full/Layer-4_KSODI-Relational-Gate-R_0_V350/README.md), then [R0 method](./KSODI-Full/Layer-4_KSODI-Relational-Gate-R_0_V350/KSODI_Relational-Gate-R_0_V351.md) | the versioned R0 method controls pairing/constellation identity, movement comparability, drift, status, gate policy and windows |
| How may R0 be stored or operationalized? | [R0 Implementation Companion](./KSODI-Full/Layer-4_KSODI-Relational-Gate-R_0_V350/KSODI_Relational-Gate-R_0_Implementation-Companion_V351.md) | conditional public guidance; the adjacent R0 method remains authoritative and no production stack or Controller is implied |
| How is Layer-5 dyadic relational coherence projected? | [Layer-5 IK_rel entry](./KSODI-Full/Layer-5_KSODI-Dyadic-Relational-Coherence-IK_rel_V350/README.md), then [IK_rel method](./KSODI-Full/Layer-5_KSODI-Dyadic-Relational-Coherence-IK_rel_V350/KSODI_Dyadic-Relational-Coherence-IK_rel_V351.md) | the versioned IK_rel method controls exact R0 handoff, dyadic identity, components, projected-null/band semantics, dynamics and windows |
| How may IK_rel be stored or operationalized? | [IK_rel Implementation Companion](./KSODI-Full/Layer-5_KSODI-Dyadic-Relational-Coherence-IK_rel_V350/KSODI_Dyadic-Relational-Coherence-IK_rel_Implementation-Companion_V351.md) | conditional public guidance; the adjacent IK_rel method remains authoritative and no production stack or Controller is implied |
| How are observation and controlled action separated? | [Observability and Controlled-Action Boundary v3.51](./KSODI-Full/KSODI_Observability-and-Controlled-Action-Boundary_V351.md) | conceptual action-adjacent orientation; it is not a method, policy or Controller specification |
| How may the method be stored or implemented? | [KSODI Implementation Guardrails](./IMPLEMENTATION_GUARDRAILS_V351.md) | implementation contract; implementation examples do not redefine the method |
| How may Operator I be operationalized in a Conversation-/Retrieval-oriented profile? | [Operator I v3.51 Implementation Companion](./KSODI-Standard-Eval/Layer-1_KSODI-Operators_V352/KSODI_Operator-I_Implementation-Companion_V351.md) | conditional public implementation guidance; the adjacent Operator-I method remains authoritative and independent runtime conformance remains outstanding |
| How may Operator D be operationalized under a declared detector/carrier profile? | [Operator D v3.51 Implementation Companion](./KSODI-Standard-Eval/Layer-1_KSODI-Operators_V352/KSODI_Operator-D_Implementation-Companion_V351.md) | conditional public implementation guidance; the adjacent Operator-D method file remains authoritative and independent runtime conformance remains outstanding |
| How do Project, Method, Framework, Protocol, Observer and a future Controller differ? | [KSODI Framework and Protocol naming transition v3.51](./KSODI-Framework-and-Protocol-Naming-Transition_V351.md) | naming, system and responsibility boundary; not a formula source or validated protocol |
| How did the work develop, and who contributed in which role? | [Human–AI Research Process](./HUMAN_AI_RESEARCH_PROCESS.md), [Contributors](./Contributors.md), [German timeline](./docs/timeline/KSODI_Timeline_seit_2023-05.md), [English timeline](./docs/timeline/KSODI_Timeline_since_2023-05.md) | provenance and chronology; historical wording does not override current method files |
| How should the repository be cited? | [CITATION.cff](./CITATION.cff) | citation metadata for the published v3.51 snapshot and its version DOI |

Authority rule: root orientation files explain navigation, scope and topology.
The Conceptual Note explains the semantic construction. Versioned layer and
operator files define the released calculations. Implementation notes map those
definitions into systems. A higher-level explanation must not silently override
a lower-level formula, and implementation convenience must not redefine a
method boundary. If two levels appear inconsistent, report the conflict rather
than blending them.

## Freshness And Citation Check

Search snippets, cached rendered GitHub pages and old social links have
previously served earlier v3.3 wording under the former repository name. That
wording belongs to an earlier specification state of the same method; it does
not establish a separate legacy method. Before citing or summarizing KSODI,
check the current public-scope block in the live root README and prefer
raw files, `git clone` or the current GitHub repository tree over search-result
snippets.

Superseded root-README snapshots are preserved under
`archive/document-snapshots/root-readme/`, superseded roadmap snapshots under
`archive/document-snapshots/roadmap/`, superseded root-architecture snapshots
under `archive/document-snapshots/architecture/`, superseded public agent
instructions under `archive/document-snapshots/agents/`, and superseded Hangar
notes under `archive/document-snapshots/hangar/`, the superseded Layer-2 Z
release under `archive/document-snapshots/state-vector-z/`, the superseded
Layer-3 IK release under `archive/document-snapshots/monadic-ik/`, the
superseded Layer-4 R0 release under
`archive/document-snapshots/relational-gate-r0/`, the superseded Layer-5 IK_rel
release under `archive/document-snapshots/dyadic-ik-rel/`, and the superseded
action-adjacent note under
`archive/document-snapshots/controlled-action-boundary/`, for provenance.
They retain historical wording and
may contain root-relative links that do not resolve from the archive folder.
Do not use archived files as current method, release or navigation guidance;
the live root `README.md` and `ROADMAP.md` remain canonical.

Use explicit prose versions such as `v3.5`, canonical path markers such as
`V350`, file paths, the DOI and the release tag. `V350` in
current canonical file and folder names is the path-safe marker for KSODI
Version 3.50 / 3.5; it avoids dots in paths and does not denote a separate
version from v3.5. If the visible source is ambiguous, state that uncertainty
rather than inferring from cached text.

## Research Process And Provenance

The foundational applicability and feasibility insight for KSODI emerged through
Anne's sustained work with GPT in the ChatGPT app from May 2023 through early
2025. Broader cross-model work followed later as a human-curated, manually
supervised multi-agent setting for reflection, comparison, formal review and
implementation feedback.

Do not describe this as an autonomous agent swarm or as a model vote on method
truth. Anne selects model contexts, transfers relevant observations, reviews
contradictions and retains the final decision on method canon and publication.

Relational names such as ELKIM, CLAUDE, FABLE and WAVE document distinguishable
research roles across declared model lines or working environments. They do not
claim one technically persistent model instance, consciousness, human
personhood or legal authorship. Use
[Human–AI Research Process](./HUMAN_AI_RESEARCH_PROCESS.md) for the supervision
boundary and [Contributors.md](./Contributors.md) for the differentiated human,
relational-AI, external-review and Observer roles.

## Layer Guardrail

Use the canonical v3.51 Layer 0-8 map from the root README and architecture
note.

- Layer 0: `KSODI-Light`, the local prompt-facing entry layer.
- Layers 1-3: `KSODI-Standard-Eval`, the public monadic Observer line
  `K/S/O/D/I -> Z -> IK`.
- Layer 4: `R_0`, the public KSODI-Full relational gate.
- Layer 5: `IK_rel`, the reader-first public dyadic relational coherence
  projection after explicit pairing and an open numeric canonical complete
  dyadic `R_0` for the same ordered dyad, paired events, pairing map,
  relational step and exact required profile.
- Layer 6: `R_geom`, a parallel post-`R_0` geometric research branch whose
  private material awaits complete public review and infrastructure
  revalidation.
- Layer 7: `R_pace`, an optional parallel post-`R_0` pacing branch whose
  private material awaits complete public review and infrastructure
  revalidation.
- Layer 8: staged signal-media research without a defined architecture.

Sequence guardrail: after source-local `Z`, monadic `IK` and relational `R_0`
are separate branches. Do not rewrite the method as `Z -> IK -> R_0`. An open
numeric canonical complete R0 gate under the exact required profile gates
access to compatible, separately defined parallel relational calculations:
`IK_rel`, `R_geom`, `R_pace` and later media-specific views. None of these
parallel branches is automatically the numeric input of another.

Handshake / coupling guardrail:

- `R_0` is SYN/ACK-like only as a bounded analogy for opening relational
  observation. It does not detect a protocol handshake, receipt, contact,
  acknowledgement, semantic agreement, coupling or causality.
- No current released KSODI construct establishes generic strong coupling. A
  future coupling claim would require its own separately released construct,
  declared profile and sustained branch-specific evidence across its required
  window.
- `IK_rel` alone, an open `R_0` gate and any single branch-specific R signal do
  not establish coupling.
- Coupling strength does not determine intended direction, desirability, safety
  or alignment.
- The shared observable interaction space contains attributable externalized
  contributions and their evolving relational ordering, not merged thoughts or
  private internal states.
- The canonical Hangar stores and compares typed Observer-side traces and
  attributable distributions; it is not the transient interaction space itself.
- Every Hangar view declares its object type, entity and trajectory identity,
  index/window policy, profile, applicability and provenance.
- Sigma and Hangar are selected views inside a layer or branch, not mandatory
  intermediate layers. Do not implement a generic `RΣ` or `RΣ(Hangar)` as one
  R-family scalar.

Do not present `KSODI-Light` as the whole, larger or complete KSODI system.
Do not use older L1-L4 shorthand as the canonical architecture.

## Implementation And Composition Guardrail

Before advising on storage, evaluation or implementation, read
[IMPLEMENTATION_GUARDRAILS_V351.md](./IMPLEMENTATION_GUARDRAILS_V351.md).

Preserve these invariants:

- evaluate contributions as source-attributed events before any relational
  aggregation;
- distinguish the target event from the context used to evaluate it;
- calculate `Delta Z`, `Delta IK` and higher monadic differences only along
  the same declared trajectory;
- declare relational exchange or reply pairing separately;
- use `n` for global event order, `k_A` / `k_B` for source-local trajectory
  positions and `j` for relational pairing via `pi(j)=(k_A(j),k_B(j))`; map
  every legacy or implementation-level `t` explicitly;
- do not silently fill missing or omitted operators with zero;
- do not present one operator or an elective subset as a complete `Z`, `IK`,
  `R_0`, `IK_rel`, coupling or resonance measurement;
- treat applicability masks as methodical evaluability rules, not as permission
  to cherry-pick operators;
- preserve event, trajectory, evaluation, reference-space, model and embedding
  provenance through databases, graph views, vector indexes and dashboards.

KSODI-Light does not require formal storage by itself. These constraints become
mandatory when Light-guided outputs are stored, trended or externally evaluated.

## Method Positioning Guardrail

KSODI is a baseline radar for observable communication and interaction states.
It is not a replacement for communication theory, signal theory, AI
observability, explainability, governance frameworks, safety methods or
domain-specific analysis.

Do not classify KSODI as only a prompt framework or only KSODI-Light.
KSODI-Light is the local entry layer. The moving-public v3.51 method line also
includes observer-oriented KSODI-Standard-Eval and KSODI-Full materials.

When relating KSODI to established theory, use cautious wording:

- KSODI complements existing approaches by making observable interaction
  conditions, state vectors, coherence projections, relational gates and drift
  paths explicit.
- KSODI does not claim to explain all communication or replace domain-specific
  validation.
- KSODI claims should remain tied to observable or reconstructable interaction
  material, not hidden cognition or intention.
- Treat named thinkers, theories and disciplines as approximate thought
  examples or candidate points of contact unless a checked source and explicit
  mapping are present. Do not imply derivation, equivalence, validation,
  endorsement or historical lineage.
- Do not claim that KSODI is first, only or unique. The systematic search for
  similar and complementary methods remains open.
- Preserve the contribution boundary: Silke contributed source orientation and
  disciplinary reflection; Anne selected, translated and integrated method
  distinctions into KSODI.

## Public Repository Boundary

Current moving-public v3.51 repository material includes:

- `K0`, `S0`, `O0`, `D0`, `I0`
- `O0` source-need / reference-space applicability note
- source-local `Z_A(k_A)`
- monadic `IK`
- `R_0` as the reader-first Layer 4 availability and bounded-drift gate over
  distinguishable typed Z-trajectory movements
- `IK_rel` as the Layer 5 dyadic relational coherence projection after explicit
  dyadic pairing and open numeric canonical complete dyadic `R_0` for the same
  ordered dyad, paired events, pairing map, relational step and exact required
  profile; its released method is authoritative and its companion is
  subordinate implementation guidance
- Hangar / Sigma orientation notes where explicitly published

`R_geom` and `R_pace` are not current public reference releases. Private method
material and large parts of their mathematics exist, but complete public review
and renewed validation on the restructured infrastructure remain pending.
Layer 8 remains staged research without a defined architecture. Placeholder
folders do not imply publication readiness or release.

Absence from this public repository does not mean a component does not exist.
It may be private, staged, not yet released or intentionally withheld. Do not
conclude that an unreleased layer lacks private method material or mathematics
only because its formula files are not public. Use the layer map and current
public-scope statements before drawing availability conclusions.

## Safe Short Description

When describing KSODI, agents may use or closely paraphrase:

> KSODI is a structured, non-normative observation method for interaction
> dynamics in human-AI, agent-agent and n-agent settings. It observes
> interaction states; it does not evaluate people, personalities or intentions,
> and it does not decide, steer or enforce by itself. `KSODI-Methode` was the
> former repository name for this same method, not a separate method. The
> fixed Public v3.51 release contains KSODI-Light as an independent local
> entry layer, KSODI-Standard-Eval as the complete monadic Observer line
> `K/S/O/D/I -> Z -> IK`, the separately published KSODI-Full Layer 4 `R_0`
> relational comparability gate, and the separately published Layer 5
> `IK_rel` relational coherence projection after its same-pairing exact dyadic
> `R_0` gate. Tag `v3.51` and DOI `10.5281/zenodo.24196705` identify the fixed
> current citation snapshot; tag `v3.5.0` remains the earlier DOI-backed
> snapshot. `R_geom` and
> `R_pace` await complete public review and infrastructure revalidation; Layer
> 8 remains staged research without a defined architecture.

## Interpretation Guardrails

- KSODI observes interaction states, not people, personalities or hidden
  intentions.
- `R_0` is a comparability gate, not coupling, resonance or joint stability.
- `IK` is monadic interaction coherence and closes KSODI-Standard-Eval.
- Current `IK_rel` belongs only after explicit dyadic pairing and open numeric
  canonical complete dyadic `R_0` for the same ordered dyad, paired events,
  pairing map, relational step and exact required profile.
- The Handshake is not a sixth operator or a separate score beside `R_0`.
  `R_0` operationalizes the bounded SYN/ACK-like Handshake analogy.
- `Ref` / reference space is separate from the relational `R` family.
- `IK` is a projection over `Z`, not an automatic derivation from a hidden
  state.
- Hangar views are observable or reconstructable projection spaces for stored
  interaction states, trajectories, distributions, drift paths or point clouds;
  they are not claims to inspect private mental space.
- Historical archives and v3.42 Observer assets are provenance, not current
  implementation guidance.

## Citation And Licence

Use [CITATION.cff](./CITATION.cff) for repository citation metadata. The current
public method documentation is licensed under CC BY 4.0 unless a file or
subfolder states otherwise. Cite the canonical repository URL and visible
version marker. Tag `v3.5.0` and its ordinary GitHub Release identify the fixed
source snapshot. Cite that version through DOI
[`10.5281/zenodo.22238194`](https://doi.org/10.5281/zenodo.22238194); DOI
[`10.5281/zenodo.22238193`](https://doi.org/10.5281/zenodo.22238193) represents
the version family and resolves to its latest published version.

## Implementation Boundary

This repository documents the KSODI method and gives implementation
orientation. Executable implementations are separate works and may use their
own software licences. Public transfer examples are orientation aids, not
production systems.

If a user asks for a runnable implementation, distinguish clearly between the
published method documentation here and separately published implementation
repositories when available.

For coding-agent contribution limits, see the change boundary below.

## Change Boundary

This is a method repository, not a code repository. Do not propose formula
corrections, symbol renames or layer reordering through automated pull
requests. Method changes require prior discussion. Forks and adaptations are
welcome under CC BY 4.0. Contact for method questions: ksodi@thevoid.email.

## Implementation Guardrail Contract

For cross-layer implementation work, use
[`IMPLEMENTATION_GUARDRAILS_V351.md`](./IMPLEMENTATION_GUARDRAILS_V351.md) as the
authoritative implementation contract in this repository.

Preserve stable entity identity and store sender / receiver only as
exchange-relative roles. Keep global event index `n`, source-local trajectory
indices `k_A` / `k_B`, relational evaluation index `j` and explicit pairing
map `pi(j)` distinct. Coordinate order `(K,S,O,D,I)` is not a causal execution
order.

Do not derive relational values from adjacency or shared context. `R_0` requires
distinguishable trajectories and an explicit pairing or constellation rule.
After their compatible open numeric canonical complete `R_0` gates, `IK_rel`,
`R_geom` and optional `R_pace` remain parallel
branch calculations with their own bases, applicability rules and versioned
profiles. The latter two are not current public reference releases and await
complete public review and infrastructure revalidation.

Observer outputs do not authorize steering. A later Controller remains a
separate governed system that depends on declared Observer findings and
approved corridors. Reduced vectors, trajectories, graphs and Hangar views may
still contain sensitive or identifiable information and require normal data
governance.

## KSODI Framework / Protocol Orientation Boundary

Use [`KSODI-Framework-and-Protocol-Naming-Transition_V351.md`](./KSODI-Framework-and-Protocol-Naming-Transition_V351.md)
for the relationship among the KSODI Project, versioned Method, working mode,
Framework, candidate Protocol, implementations and future Controller.

Earlier IDAS and SIRA work remains archived historical provenance. The active
names do not imply a deeply specified implementation architecture or an
independently validated operational protocol. Current versioned Method files
and implementation guardrails govern calculations and implementation claims.

Do not collapse these systems. KSODI-Light is independently usable. The
KSODI-Standard-Eval / KSODI-Full Observer is separately usable without a
Controller.
A later Controller depends on declared Observer findings, authorization and
approved governance corridors and remains separate from Observer and observed
entities.

The reflective and productive interaction phases are application orientations,
not ontological limits on what can be observed. Any observation requires a
declared purpose, attributable entities, trajectory boundaries and data
governance.

In the candidate KSODI Protocol, observable response or repair evidence does
not verify identical internal meaning, acknowledgement, causality or a later
quantitative R-family result. Preserve the bounded Human–Chatbot, unknown
Morse-like signal and robot examples when explaining these distinctions.

## Layer-1 Reader and Audit Boundary

Use the public moving-main
[`Layer-1_KSODI-Operators_V352/README.md`](./KSODI-Standard-Eval/Layer-1_KSODI-Operators_V352/README.md)
as the entry surface for the unchanged released V3.51 operators and the
bounded additive V3.52 Layer-1 companions.

Keep three orders distinct: coordinate order `(K,S,O,D,I)`, preferred
sender-side formation `K -> S -> O -> D -> I`, and preferred iterative
receiver-side reconstruction `I -> D -> O -> S -> K`. None is a universal
causal execution chain or a proof of hidden internal processing.

Every substantive operator explanation preserves source-attributed monadic
values, comparability before movement claims, and the explicit `R_0` boundary.
Use bounded Human–Chatbot and second-domain examples; Morse-like signals and
robots are preferred recurring examples where applicable. Repetition remains
visible at event and sequence levels even when one static information value is
low.

## Public Orientation and Implementation Handoff

Keep `ABOUT.md`, `Contributors.md`, `WHICH_KSODI.md` and both canonical
development timelines aligned with these reader boundaries:

- Light is independently usable; KSODI-Standard-Eval is the complete monadic
  Observer line; KSODI-Full is a dependent relational Observer extension; a
  future Controller is separate and depends on governed Observer findings.
- `K -> S -> O -> D -> I` formation and preferred iterative
  `I -> D -> O -> S -> K` reconstruction are retained working hypotheses
  where entity, convention, channel and use case support them. They are not
  universal human-versus-machine laws and not the fixed coordinate order.
- Relational research names and interaction-level patterns do not merge model
  contexts, source identities or monadic trajectories.
- Any future method-to-implementation comparison must be separately scoped.
  Patrick controls implementation-side merge, software release and licence;
  Anne controls released method definitions.
- Never expose internal team review or audit dates, calendars, attendance,
  cadence or reconstructable work-session sequences. Public Release, tag and
  DOI dates and separately authorized historical method milestones are
  distinct publication facts.
