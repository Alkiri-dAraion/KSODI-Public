# Same visible word, distinct occurrences and open reference relations

Version scope: bounded V3.52 Standard-Eval explanation. The scenario introduces
no semantic-space metric, new operator, score, gate, corridor calculation or
V3.60 R-family object.

## 1. Why this small scene is useful

A nightclub is called `Werkstatt`. A fitter is repairing equipment there with
an apprentice; a toolbox is open nearby. A woman walks past. Within the same
short scene the fitter and the apprentice each say the visible word
**“Hammer!”**.

The two strings are equal. The occurrences are distinct:

- the fitter may be requesting the tool from the apprentice;
- the apprentice may be expressing admiration while looking at the woman;
- the shared venue and timing do not settle either reference by themselves;
- looking direction is a cue, not proof of the apprentice's intended meaning;
- the colloquial example illustrates polysemy and is not an evaluation of the
  person being observed.

The synthetic later statements “The one from the toolbox” and “I meant the
woman” add attributable evidence. They support different reference relations
without, by themselves, proving whether the earlier utterance function was a
request, admiration, warning or something else. They do not change the earlier
occurrences or make the later evidence available at the earlier cutoff.

## 2. One scene, two evidence cutoffs

### At t1 · What can we ask?

Read down from the scene at `t0` to the two utterances at `t1`.
The bottom row gives three questions we can ask with the evidence so far.

```mermaid
---
config:
  htmlLabels: false
  flowchart:
    padding: 26
    nodeSpacing: 40
    rankSpacing: 48
---
flowchart TB
    J["Repair task<br/>Open toolbox"]
    V["Nightclub named<br/>Werkstatt"]
    P["Woman<br/>walking past"]
    UM["U-M · Fitter<br/>to apprentice<br/>“Hammer!”"]
    UL["U-L · Apprentice<br/>“Hammer!”"]

    J --> UM
    V --> UM
    V --> UL
    P -.->|Cue only| UL

    QR["Receiver<br/>Is this a request<br/>for a tool?"]
    QO["Observer<br/>Which referents<br/>have support?"]
    QS["Sender side<br/>Possible referent<br/>and function?"]
    UM --> QR
    UM --> QO
    UL --> QO
    UM -.-> QS
    UL -.-> QS

    classDef fitter fill:#dff3ef,stroke:#167c70,color:#102a27;
    classDef apprentice fill:#f0e2f2,stroke:#7a267d,color:#321334;
    classDef question fill:#fff4d6,stroke:#a77b14,color:#35280b;
    class UM fitter;
    class UL apprentice;
    class QR,QO,QS question;
```

### At t2 · What do the speakers add?

Start with the same two occurrences at `t1`. Each column links one later
statement to a revised reading. The two original records remain distinct
and unchanged. The later statements were unavailable at the first cutoff.

```mermaid
---
config:
  htmlLabels: false
  flowchart:
    padding: 26
    nodeSpacing: 40
    rankSpacing: 48
---
flowchart TB
    UM["U-M · Fitter<br/>to apprentice<br/>“Hammer!”"]
    UL["U-L · Apprentice<br/>“Hammer!”"]
    UM --> EM["Fitter · t2<br/>“The one from<br/>the toolbox”"]
    UL --> EL["Apprentice · t2<br/>“I meant the<br/>woman”"]
    EM --> RM["U-M · t2 reading<br/>Reported referent<br/>Tool"]
    EL --> RL["U-L · t2 reading<br/>Reported referent<br/>Woman"]

    classDef fitter fill:#dff3ef,stroke:#167c70,color:#102a27;
    classDef apprentice fill:#f0e2f2,stroke:#7a267d,color:#321334;
    class UM,EM,RM fitter;
    class UL,EL,RL apprentice;
```

### How to read the figure

`U-M` and `U-L` are separate source-attributed occurrences even though their
visible text is identical. The scene contributes context and possible cues; it
does not determine the reference automatically. At cutoff `t1`, the Observer
must preserve alternatives. At `t2`, each later statement becomes a new event
linked to its earlier occurrence. It narrows the reported referent, not
automatically the utterance function. The earlier records remain unchanged.

The three questions are also distinct:

1. **Sender-side orientation:** What did the source try to indicate? Unless the
   source reports it or other evidence supports it, this remains a candidate,
   not an observed hidden intention.
2. **Receiver-side question:** What is being requested or referred to? This is
   observed only when the receiver externalizes the question or response;
   otherwise it is a declared reconstruction question.
3. **Observer question:** Which reference relations are supported by the
   evidence available at this cutoff, and which alternatives remain?

## 3. Two complementary working movements

The KSODI coordinate order remains `(K,S,O,D,I)`. The following arrows are
preferred recursive working movements for formation and reconstruction. They
are not a mandatory runtime sequence, a causal theory of cognition or a claim
that operator values are consumed one after another.

### Sender-side formation view

```mermaid
---
config:
  htmlLabels: false
  flowchart:
    padding: 26
    nodeSpacing: 40
    rankSpacing: 48
---
flowchart TB
    K["K<br/>Scene and purpose"]
    S["S<br/>Form and<br/>arrangement"]
    O["O<br/>Candidate reference"]
    D["D<br/>Distinguishable<br/>expression"]
    I["I<br/>Externalized<br/>contribution"]
    K --> S --> O --> D --> I
    I -.->|A response may<br/>reopen the frame| K
```

`K → S → O → D → I` asks how an attributable contribution can be formed from
a situated context into an externally available impulse or information
contribution. It does not prove that the source consciously performed five
steps or that the Method must calculate the operators in this order.

### Receiver/Observer reconstruction view

```mermaid
---
config:
  htmlLabels: false
  flowchart:
    padding: 26
    nodeSpacing: 40
    rankSpacing: 48
---
flowchart TB
    I["I<br/>Available signal<br/>or contribution"]
    D["D<br/>What can we<br/>distinguish here?"]
    O["O<br/>What could it<br/>refer to?"]
    S["S<br/>How is it<br/>structured?"]
    K["K<br/>Which context<br/>changes the reading?"]
    N["Observation limit<br/>Reference may<br/>remain open"]
    I --> D --> O --> S --> K
    K -.->|A changed frame<br/>creates a new impulse| I
    D -.->|No adequate trace| N
```

`I → D → O → S → K` starts from what reached the declared observation space.
Some signal or contribution must become available and sufficiently
distinguishable before this route can responsibly reconstruct reference,
structure and context for that event. If no adequate trace arrives, the
message goes “into nothing” only **for this declared observation route**. It
does not prove that no context, structure, referent or interaction existed.
An open reference assignment belongs to the observation and provenance route;
it is not automatically an operator result status. Only a declared operator
application may return one of its applicable versioned typed results. If an
occurrence itself was not observed, the instrument must not invent an event ID,
operator application or IK result for it.

Both movements are recursive. New context can change what becomes
distinguishable; a new distinction can reopen the proposed object or
structure; a later contribution creates another attributable event and
cutoff.

## 4. What the example preserves for implementation

```text
matching visible text alone does not determine
  occurrence identity
  source or addressee
  referent
  evidence cutoff
  reconstruction history
```

A developer therefore retains at least occurrence, source, addressee or
explicitly unresolved role, carrier, exact text, scene/cutoff, question,
reference candidate or open assignment, supporting evidence and later
reassessment links. OCR,
an embedding or an LLM may propose a relation, but the proposal keeps its own
instrument and run identity. A deterministic rule can check types and exact
relations; it cannot make an unsupported semantic assignment true by repeated
execution.

For governance, the figure separates the observed utterance, the declared
question, a later report, the Observer reconstruction and the displayed
explanation. For information security and data protection, the retained
source, context and derived relations may remain sensitive or linkable even
when the visible word is ordinary. Access, purpose, retention, integrity and
sanitization therefore apply to the complete record route, not only to the
word `Hammer`.

## 5. Display and nonclaims

Read each diagram from top to bottom. The labels identify the evidence
cutoffs. Spacing measures neither duration nor semantic distance. Node proximity,
colour and arrows are not KSODI values. The figure does not show LLM internal
states, prove uptake, recover private intention, establish identical meaning
or validate a domain profile.

## 6. Related reading

- [Standard-Eval root reader](./README.md)
- [Observation Data and Lineage Model V3.52](../KSODI-Observation-Data-and-Lineage-Model_V352.md)
- [Layer-3 IK reader](./Layer-3_KSODI-Monadic-Interaction-Coherence-IK_V352/README.md)

This page is an explanatory V3.52 reader. The versioned Method files and their
declared evidence, profile and applicability contracts remain authoritative.
