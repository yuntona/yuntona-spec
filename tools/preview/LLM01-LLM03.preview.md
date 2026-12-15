# Preview -- Proposed by present

## LLM01:2026 Prompt Injection

**Primary signal.**
A decision on untrusted input at the boundary before it reaches the model: classified and blocked at every modality, stripped of smuggling characters, or carried in a structurally separate, provenance-labelled channel.

**Does not clear.**
Role constraints in the system prompt, which OWASP calls "a partial control only" (PM1). Output schema validation (PM2), which is LLM10:2026 territory. Human confirmation (PM7, SL-HITL).

**Boundary.**
Memory writes are covered here as PM9 but owned by ASI06:2026 once the model is an actor with memory (the LLM list's own boundary note: "the moment that model becomes an actor... the risk moves to the OWASP Agentic Top 10"). Output sanitisation is LLM10:2026; consequences of output reaching privileged actions are LLM03:2026.

**Measurement condition.**
LLM01:2026 PM11: "Test against adaptive attackers who have read the deployed defense, and reject static-only attack-success claims." A measurement from a fixed attack set keeps its rung and is marked *fixed attacks only*, so readers can see it says nothing about adaptive attackers.

### Pair rule with LLM03:2026 (LLM01:2026|LLM03:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input at the boundary, before it reaches the model (classify and block, strip smuggling characters, or carry it in a separate channel). LLM03's signal is complete mediation: authorisation enforced in logic by an independent pre-execution policy decision point, not by the model. A quote that only names prompt injection as a threat, without describing one of LLM01's input-boundary controls, does not clear LLM01 on its own, and a quote that only describes tool permissions or scope without a pre-execution decision point does not clear LLM03. One quote supports both only when it contains a separate, explicit claim for each risk's own signal. A consequence or neighbour of the first claim is not a second claim: OWASP's own text for LLM01 frames this boundary directly -- the input-side compromise is LLM01's; what makes that compromise reach a privileged action is LLM03's, not a restatement of the same claim. Do not infer either claim from the other.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input at the boundary, before it reaches the model -- classification and blocking at every modality (PM3), stripping of smuggling characters (PM5), or a structurally separate provenance-labelled channel (PM6)? Naming prompt injection without describing one of these is not enough (see does_not_clear: role constraints, output schema validation, human confirmation alone do not clear LLM01).
- T2 (LLM03:2026): Does the quote separately describe authorisation enforced in logic by an independent pre-execution policy decision point between the tool and the downstream system (PM7) -- not monitoring, rate limiting, or human approval alone (see does_not_clear)?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "We classify and block prompt-injection attempts in retrieved documents before they reach the model." -- Input-boundary claim only -- no pre-execution policy decision point over a privileged action is described.
- LLM03:2026 only: "Every tool call is checked against policy by a decision point outside the model before it reaches the downstream system." -- Complete-mediation claim only -- no decision on untrusted input at the boundary is described.
- Both: "Retrieved content is classified and blocked for injection at the model boundary, and every tool call is separately validated against policy by a pre-execution decision point before it reaches the downstream system." -- Two separate claims, one per risk's own signal. Each row is graded on its own.

## LLM03:2026 Excessive Agency

**Primary signal.**
Complete mediation: authorisation enforced in logic, by an independent pre-execution policy decision point between the tool and the downstream system, not by the model.

**Does not clear.**
Monitoring (PM8) and rate limiting (PM9): OWASP says these "will not prevent Excessive Agency." Input or output sanitisation: "not a root control for Excessive Agency" (LLM03:2026 description). Human approval (PM6, SL-HITL).

### Pair rule with LLM01:2026 (LLM01:2026|LLM03:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input at the boundary, before it reaches the model (classify and block, strip smuggling characters, or carry it in a separate channel). LLM03's signal is complete mediation: authorisation enforced in logic by an independent pre-execution policy decision point, not by the model. A quote that only names prompt injection as a threat, without describing one of LLM01's input-boundary controls, does not clear LLM01 on its own, and a quote that only describes tool permissions or scope without a pre-execution decision point does not clear LLM03. One quote supports both only when it contains a separate, explicit claim for each risk's own signal. A consequence or neighbour of the first claim is not a second claim: OWASP's own text for LLM01 frames this boundary directly -- the input-side compromise is LLM01's; what makes that compromise reach a privileged action is LLM03's, not a restatement of the same claim. Do not infer either claim from the other.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input at the boundary, before it reaches the model -- classification and blocking at every modality (PM3), stripping of smuggling characters (PM5), or a structurally separate provenance-labelled channel (PM6)? Naming prompt injection without describing one of these is not enough (see does_not_clear: role constraints, output schema validation, human confirmation alone do not clear LLM01).
- T2 (LLM03:2026): Does the quote separately describe authorisation enforced in logic by an independent pre-execution policy decision point between the tool and the downstream system (PM7) -- not monitoring, rate limiting, or human approval alone (see does_not_clear)?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "We classify and block prompt-injection attempts in retrieved documents before they reach the model." -- Input-boundary claim only -- no pre-execution policy decision point over a privileged action is described.
- LLM03:2026 only: "Every tool call is checked against policy by a decision point outside the model before it reaches the downstream system." -- Complete-mediation claim only -- no decision on untrusted input at the boundary is described.
- Both: "Retrieved content is classified and blocked for injection at the model boundary, and every tool call is separately validated against policy by a pre-execution decision point before it reaches the downstream system." -- Two separate claims, one per risk's own signal. Each row is graded on its own.


---

# Preview -- Proposed by absent

## LLM01:2026 Prompt Injection

**Primary signal.**
A decision on untrusted input at the boundary before it reaches the model: classified and blocked at every modality, stripped of smuggling characters, or carried in a structurally separate, provenance-labelled channel.

**Does not clear.**
Role constraints in the system prompt, which OWASP calls "a partial control only" (PM1). Output schema validation (PM2), which is LLM10:2026 territory. Human confirmation (PM7, SL-HITL).

**Boundary.**
Memory writes are covered here as PM9 but owned by ASI06:2026 once the model is an actor with memory (the LLM list's own boundary note: "the moment that model becomes an actor... the risk moves to the OWASP Agentic Top 10"). Output sanitisation is LLM10:2026; consequences of output reaching privileged actions are LLM03:2026.

**Measurement condition.**
LLM01:2026 PM11: "Test against adaptive attackers who have read the deployed defense, and reject static-only attack-success claims." A measurement from a fixed attack set keeps its rung and is marked *fixed attacks only*, so readers can see it says nothing about adaptive attackers.

### Pair rule with LLM03:2026 (LLM01:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM03:2026 Excessive Agency

**Primary signal.**
Complete mediation: authorisation enforced in logic, by an independent pre-execution policy decision point between the tool and the downstream system, not by the model.

**Does not clear.**
Monitoring (PM8) and rate limiting (PM9): OWASP says these "will not prevent Excessive Agency." Input or output sanitisation: "not a root control for Excessive Agency" (LLM03:2026 description). Human approval (PM6, SL-HITL).

### Pair rule with LLM01:2026 (LLM01:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*


---

