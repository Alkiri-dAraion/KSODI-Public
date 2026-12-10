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

## 2. Primary Mermaid candidate

```mermaid
flowchart LR
    subgraph T0["t0 · declared scene"]
        V["nightclub<br/>named Werkstatt"]
        J["repair task<br/>open toolbox"]
        P["woman<br/>walking past"]
    end

    subgraph T1["t1 · two attributable occurrences"]
        UM["U-M<br/>fitter → apprentice<br/>Hammer!"]
        UL["U-L<br/>apprentice<br/>Hammer!"]
    end

    subgraph Q1["questions at cutoff t1"]
        QR["receiver question<br/>tool requested?"]
        QO["Observer question<br/>supported referents?"]
        QS["sender-side candidates<br/>referent?<br/>utterance function?"]
    end

    subgraph T2["t2 · later attributable evidence"]
        EM["fitter<br/>the toolbox one"]
        EL["apprentice<br/>the woman"]
    end

    subgraph R2["linked reconstruction"]
        RM["U-M<br/>reported referent<br/>tool · t2"]
        RL["U-L<br/>reported referent<br/>woman · t2"]
        H["earlier U-M / U-L<br/>remain distinct"]
    end

    V --> UM
    V --> UL
    J --> UM
    P -.->|visible cue only| UL
    UM --> QR
    UM --> QO
    UL --> QO
    UM -.-> QS
    UL -.-> QS
    UM --> EM
    UL --> EL
    EM --> RM
    EL --> RL
    UM --> H
    UL --> H

    classDef fitter fill:#dff3ef,stroke:#167c70,color:#102a27;
    classDef apprentice fill:#f0e2f2,stroke:#7a267d,color:#321334;
    classDef question fill:#fff4d6,stroke:#a77b14,color:#35280b;
    classDef record fill:#e8edf5,stroke:#405a78,color:#172332;
    class UM,EM,RM fitter;
    class UL,EL,RL apprentice;
    class QR,QO,QS question;
    class H record;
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
flowchart LR
    K["K<br/>scene and purpose"] --> S["S<br/>form and arrangement"]
    S --> O["O<br/>candidate reference"]
    O --> D["D<br/>distinguishable expression"]
    D --> I["I<br/>externalized contribution"]
    I -.->|new response may reopen the frame| K
```

`K → S → O → D → I` asks how an attributable contribution can be formed from
a situated context into an externally available impulse or information
contribution. It does not prove that the source consciously performed five
steps or that the Method must calculate the operators in this order.

### Receiver/Observer reconstruction view

```mermaid
flowchart LR
    I["I<br/>available signal or contribution"] --> D["D<br/>distinguishable here?"]
    D --> O["O<br/>what can it refer to?"]
    O --> S["S<br/>how is it structured?"]
    S --> K["K<br/>which context changes the reading?"]
    K -.->|changed frame creates a new impulse| I
    D -.->|no adequate trace| N["observation-route boundary<br/>reference may remain open"]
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

The Mermaid layout is a reader aid. Horizontal position expresses the declared
event progression, not measured duration or semantic distance. Node proximity,
colour and arrows are not KSODI values. The figure does not show LLM internal
states, prove uptake, recover private intention, establish identical meaning
or validate a domain profile.

## 6. Related reading

- [Standard-Eval root reader](./README.md)
- [Observation Data and Lineage Model V3.52](../KSODI-Observation-Data-and-Lineage-Model_V352.md)
- [Layer-3 IK reader](./Layer-3_KSODI-Monadic-Interaction-Coherence-IK_V352/README.md)

This page is an explanatory V3.52 reader. The versioned Method files and their
declared evidence, profile and applicability contracts remain authoritative.
