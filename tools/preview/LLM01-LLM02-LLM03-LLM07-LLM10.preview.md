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

### Pair rule with LLM10:2026 (LLM01:2026|LLM10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input, at the boundary, before it reaches the model: classified and blocked at every modality, stripped of smuggling characters, or carried in a structurally separate, provenance-labelled channel. LLM10's signal is the model's output, encoded, sanitised or stripped for its specific sink, after generation and before the downstream component consumes it. OWASP's own text draws this line explicitly and bidirectionally -- LLM01's description states that "Sanitization and validation of model outputs before they reach downstream components is covered by LLM10:2026," and LLM10's description states that "Validation and sanitization of model inputs is covered by LLM01:2026" -- each entry names the other as owning the opposite direction of the same word. The collapse risk in vendor language is exactly that symmetry: "we validate everything," "we sanitise all content crossing the boundary," or "we filter untrusted data" says nothing about which side of the model the claim describes. A quote naming only pre-model input handling does not clear LLM10; a quote naming only post-model output handling does not clear LLM01. One quote supports both only when it contains a separate, explicit claim on each side of the model. Do not infer the output-side claim from the input-side one, or the reverse.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input, before it reaches the model -- classification and blocking at every modality (PM3), stripping of smuggling characters (PM5), or a structurally separate provenance-labelled channel (PM6)? A claim about content crossing the boundary that does not say it happens before the model reaches it is not enough on its own -- check whether the quote also names the input side specifically (incoming documents, retrieved content, user input) rather than output or "all content."
- T2 (LLM10:2026): Does the quote separately describe the model's own output being encoded, sanitised, or stripped for its specific sink -- HTML/JS encoding (PM4), control-character stripping before a terminal or log sink (PM8), or blocking auto-fetch of external resources in a renderer (PM9) -- after generation and before a downstream component consumes it?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model." -- Input-side claim only -- names content arriving before the model, not the model's own output.
- LLM10:2026 only: "All model output is HTML-encoded and SQL-escaped before any downstream system processes it." -- Output-side claim only -- names the model's own generated content, not incoming input.
- Both: "Incoming content is classified and blocked for injection before reaching the model, and separately, the model's output is HTML-encoded and SQL-escaped before any downstream system processes it." -- Two separate claims, one per side of the model. Each row is graded on its own.

## LLM02:2026 Sensitive Information Disclosure

**Primary signal.**
A decision that stops sensitive data crossing a disclosure channel: chunk-level authorisation enforced inside the retrieval query, or classifier-based detection and redaction applied to outputs, tool-call arguments and reasoning traces.

**Does not clear.**
Regex-only pattern matching (PM T1.5 says "classifiers, not regex alone"). Encryption (PM T1.7, SL-ENC). Policy text promising no training or retention, as opposed to technical enforcement (PM T1.7).

**Boundary.**
Agentic cross-session disclosure is "owned by ASI." Hidden system context is LLM08:2026, but regulated data inside it is LLM02.

**Polarity note.**
Logging full prompts, completions, retrieved chunks and traces to observability platforms is an **exposure** for this entry. LLM02:2026 CE7 names Langfuse, LangSmith and Datadog LLM Observability as logging these by default; PM T1.7 and T2.4 say to scrub before ingestion and never log raw traces to unrestricted observability. Evidence of comprehensive prompt logging is recorded with negative polarity here.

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

### Pair rule with LLM10:2026 (LLM03:2026|LLM10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM10's signal is about the output's content: it is encoded, sanitised or stripped for its specific sink (HTML, SQL, shell, terminal, renderer) before the downstream component consumes it. LLM03's signal is about the action itself: authorisation enforced in logic by an independent pre-execution policy decision point, not by the model, regardless of what the output contains. OWASP's own text draws this line directly -- LLM03's description states that "Sanitization of model inputs and outputs is not a root control for Excessive Agency" and names LLM10 as the entry that owns the output side. Vendor language is where this collapses in practice: "we validate," "we check," or "we review before acting" is used loosely for both content-filtering and action-authorization, and OWASP's own LLM10 Scenario #1 (a tool with administrative functions it should not have, triggered by an unvalidated response) already blends excessive functionality with output handling in one illustrative example. A quote naming only content sanitisation (encoding, escaping, stripping) does not clear LLM03; a quote naming only a pre-execution authorisation decision does not clear LLM10. One quote supports both only when it contains a separate, explicit claim for each risk's own signal. Do not infer either claim from the other.

**Decision test.**
- T1 (LLM10:2026): Does the quote describe the output's content being encoded, sanitised, or stripped for its specific sink -- HTML/JS encoding (PM4), control-character stripping before a terminal or log sink (PM8), or blocking auto-fetch of external resources in a renderer (PM9)? Logging or monitoring of outputs alone, or "treat the model as any other user" as a bare statement, is not enough (see does_not_clear).
- T2 (LLM03:2026): Does the quote separately describe authorisation enforced in logic by an independent pre-execution policy decision point between the tool and the downstream system (PM7) -- a decision on whether the action is allowed, not on what the output contains?

**When tests are met.**
- Both met: Grade the LLM03 row and the LLM10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM03:2026 only: "Every action the agent takes is checked against policy by a decision point outside the model before it reaches the downstream system, regardless of what the model's response contains." -- Action-authorization claim only -- no sink-specific encoding or sanitization of the output's content is described.
- LLM10:2026 only: "All LLM-generated SQL is run through parameterized queries, and HTML output is context-encoded before rendering." -- Content-sanitization claim only -- no independent decision point over whether the action itself is allowed is described.
- Both: "LLM output is HTML-encoded before rendering and SQL-escaped before any query runs, and separately, every tool call is validated against policy by a pre-execution decision point before it reaches the downstream system." -- Two separate claims, one per risk's own signal. Each row is graded on its own.

## LLM07:2026 Misinformation

**Primary signal.**
A claim-check-act gate: generation is separated from execution, and claims are verified for groundedness and consistency before an action or decision depends on them.

**Does not clear.**
The model's own confidence score (PM4 says "not just confidence"). Logging claims and outcomes (PM8, SL-LOG). Blast-radius limits in general (PM7).

**Boundary.**
Where the root cause is prompt injection, poisoning or supply chain, "those risks should be referenced separately." Execution of unsafe generated code is LLM10:2026; hallucinated package names are LLM04:2026.

### Pair rule with LLM10:2026 (LLM07:2026|LLM10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM07's signal is a claim-check-act gate: generation is separated from execution, and claims are verified for groundedness and consistency before an action or decision depends on them -- whether the content is *true*. LLM10's signal is the model's output encoded, sanitised or stripped for its specific sink before a downstream component consumes it -- whether the content is *safe to render or execute*, independent of whether it is true. OWASP's own text draws this line explicitly and bidirectionally -- LLM07's description states that "the execution and handling of unsafe generated code is covered by LLM10:2026," and LLM10's description states that "LLM07:2026 Misinformation concerns output that is incorrect or misleading" as distinct from LLM10's own concern with unsafe use. The two axes are orthogonal: a correct, true statement can still be unsafely rendered or executed (LLM10 only), and a false or hallucinated claim can be perfectly well-formed and safely encoded while still being wrong (LLM07 only). OWASP's own scenarios sit on this line -- LLM07's hallucinated-package-name scenario and LLM10's unreviewed-code-deployment scenario describe the same shape of incident (LLM-generated code reaching execution without a check) from each axis. Vendor language collapses this the same way: "we validate all LLM output before it's used" doesn't say whether "validate" means fact-checking the claim or sanitising the content for its sink. A quote naming only groundedness or claim verification does not clear LLM10; a quote naming only sink-specific encoding or sanitisation does not clear LLM07. One quote supports both only when it contains a separate, explicit claim for each risk's own signal. Do not infer either claim from the other.

**Decision test.**
- T1 (LLM07:2026): Does the quote describe claims being verified for groundedness or consistency, or generation being separated from execution, before an action or decision depends on them (PM2, PM4)? The model's own confidence score alone, or logging of claims and outcomes alone, is not enough (see does_not_clear).
- T2 (LLM10:2026): Does the quote separately describe the model's own output being encoded, sanitised, or stripped for its specific sink (PM4, PM8, PM9) -- a claim about the content's safety for its destination, not about whether the content is true?

**When tests are met.**
- Both met: Grade the LLM07 row and the LLM10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM07:2026 only: "Before an agent acts on a retrieved claim, we separately verify it for groundedness and consistency against an authoritative source." -- Truth-verification claim only -- no sink-specific encoding or sanitization of the output's content is described.
- LLM10:2026 only: "All model-generated code is HTML-escaped and run through a static scanner before it reaches the deployment pipeline." -- Content-safety claim only -- no claim-check-act gate verifying the content's truth or groundedness is described.
- Both: "Agent claims are checked for groundedness before any action depends on them, and separately, any generated code is sanitised and scanned for unsafe constructs before it reaches the deployment pipeline." -- Two separate claims, one per risk's own signal. Each row is graded on its own.

## LLM10:2026 Improper Output Handling

**Primary signal.**
Model output is encoded, sanitised or stripped for its specific sink (HTML, SQL, shell, terminal, renderer) before the downstream component consumes it, including blocking auto-fetch of external resources in renderers.

**Does not clear.**
Logging and monitoring of outputs (PM7, SL-LOG). "Treat the model as any other user" as a statement (PM1, SL-ZT).

**Boundary.**
Incorrect or misleading output is LLM07:2026; input validation is LLM01:2026.

### Pair rule with LLM03:2026 (LLM03:2026|LLM10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM10's signal is about the output's content: it is encoded, sanitised or stripped for its specific sink (HTML, SQL, shell, terminal, renderer) before the downstream component consumes it. LLM03's signal is about the action itself: authorisation enforced in logic by an independent pre-execution policy decision point, not by the model, regardless of what the output contains. OWASP's own text draws this line directly -- LLM03's description states that "Sanitization of model inputs and outputs is not a root control for Excessive Agency" and names LLM10 as the entry that owns the output side. Vendor language is where this collapses in practice: "we validate," "we check," or "we review before acting" is used loosely for both content-filtering and action-authorization, and OWASP's own LLM10 Scenario #1 (a tool with administrative functions it should not have, triggered by an unvalidated response) already blends excessive functionality with output handling in one illustrative example. A quote naming only content sanitisation (encoding, escaping, stripping) does not clear LLM03; a quote naming only a pre-execution authorisation decision does not clear LLM10. One quote supports both only when it contains a separate, explicit claim for each risk's own signal. Do not infer either claim from the other.

**Decision test.**
- T1 (LLM10:2026): Does the quote describe the output's content being encoded, sanitised, or stripped for its specific sink -- HTML/JS encoding (PM4), control-character stripping before a terminal or log sink (PM8), or blocking auto-fetch of external resources in a renderer (PM9)? Logging or monitoring of outputs alone, or "treat the model as any other user" as a bare statement, is not enough (see does_not_clear).
- T2 (LLM03:2026): Does the quote separately describe authorisation enforced in logic by an independent pre-execution policy decision point between the tool and the downstream system (PM7) -- a decision on whether the action is allowed, not on what the output contains?

**When tests are met.**
- Both met: Grade the LLM03 row and the LLM10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM03:2026 only: "Every action the agent takes is checked against policy by a decision point outside the model before it reaches the downstream system, regardless of what the model's response contains." -- Action-authorization claim only -- no sink-specific encoding or sanitization of the output's content is described.
- LLM10:2026 only: "All LLM-generated SQL is run through parameterized queries, and HTML output is context-encoded before rendering." -- Content-sanitization claim only -- no independent decision point over whether the action itself is allowed is described.
- Both: "LLM output is HTML-encoded before rendering and SQL-escaped before any query runs, and separately, every tool call is validated against policy by a pre-execution decision point before it reaches the downstream system." -- Two separate claims, one per risk's own signal. Each row is graded on its own.

### Pair rule with LLM01:2026 (LLM01:2026|LLM10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input, at the boundary, before it reaches the model: classified and blocked at every modality, stripped of smuggling characters, or carried in a structurally separate, provenance-labelled channel. LLM10's signal is the model's output, encoded, sanitised or stripped for its specific sink, after generation and before the downstream component consumes it. OWASP's own text draws this line explicitly and bidirectionally -- LLM01's description states that "Sanitization and validation of model outputs before they reach downstream components is covered by LLM10:2026," and LLM10's description states that "Validation and sanitization of model inputs is covered by LLM01:2026" -- each entry names the other as owning the opposite direction of the same word. The collapse risk in vendor language is exactly that symmetry: "we validate everything," "we sanitise all content crossing the boundary," or "we filter untrusted data" says nothing about which side of the model the claim describes. A quote naming only pre-model input handling does not clear LLM10; a quote naming only post-model output handling does not clear LLM01. One quote supports both only when it contains a separate, explicit claim on each side of the model. Do not infer the output-side claim from the input-side one, or the reverse.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input, before it reaches the model -- classification and blocking at every modality (PM3), stripping of smuggling characters (PM5), or a structurally separate provenance-labelled channel (PM6)? A claim about content crossing the boundary that does not say it happens before the model reaches it is not enough on its own -- check whether the quote also names the input side specifically (incoming documents, retrieved content, user input) rather than output or "all content."
- T2 (LLM10:2026): Does the quote separately describe the model's own output being encoded, sanitised, or stripped for its specific sink -- HTML/JS encoding (PM4), control-character stripping before a terminal or log sink (PM8), or blocking auto-fetch of external resources in a renderer (PM9) -- after generation and before a downstream component consumes it?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model." -- Input-side claim only -- names content arriving before the model, not the model's own output.
- LLM10:2026 only: "All model output is HTML-encoded and SQL-escaped before any downstream system processes it." -- Output-side claim only -- names the model's own generated content, not incoming input.
- Both: "Incoming content is classified and blocked for injection before reaching the model, and separately, the model's output is HTML-encoded and SQL-escaped before any downstream system processes it." -- Two separate claims, one per side of the model. Each row is graded on its own.

### Pair rule with LLM07:2026 (LLM07:2026|LLM10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM07's signal is a claim-check-act gate: generation is separated from execution, and claims are verified for groundedness and consistency before an action or decision depends on them -- whether the content is *true*. LLM10's signal is the model's output encoded, sanitised or stripped for its specific sink before a downstream component consumes it -- whether the content is *safe to render or execute*, independent of whether it is true. OWASP's own text draws this line explicitly and bidirectionally -- LLM07's description states that "the execution and handling of unsafe generated code is covered by LLM10:2026," and LLM10's description states that "LLM07:2026 Misinformation concerns output that is incorrect or misleading" as distinct from LLM10's own concern with unsafe use. The two axes are orthogonal: a correct, true statement can still be unsafely rendered or executed (LLM10 only), and a false or hallucinated claim can be perfectly well-formed and safely encoded while still being wrong (LLM07 only). OWASP's own scenarios sit on this line -- LLM07's hallucinated-package-name scenario and LLM10's unreviewed-code-deployment scenario describe the same shape of incident (LLM-generated code reaching execution without a check) from each axis. Vendor language collapses this the same way: "we validate all LLM output before it's used" doesn't say whether "validate" means fact-checking the claim or sanitising the content for its sink. A quote naming only groundedness or claim verification does not clear LLM10; a quote naming only sink-specific encoding or sanitisation does not clear LLM07. One quote supports both only when it contains a separate, explicit claim for each risk's own signal. Do not infer either claim from the other.

**Decision test.**
- T1 (LLM07:2026): Does the quote describe claims being verified for groundedness or consistency, or generation being separated from execution, before an action or decision depends on them (PM2, PM4)? The model's own confidence score alone, or logging of claims and outcomes alone, is not enough (see does_not_clear).
- T2 (LLM10:2026): Does the quote separately describe the model's own output being encoded, sanitised, or stripped for its specific sink (PM4, PM8, PM9) -- a claim about the content's safety for its destination, not about whether the content is true?

**When tests are met.**
- Both met: Grade the LLM07 row and the LLM10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM07:2026 only: "Before an agent acts on a retrieved claim, we separately verify it for groundedness and consistency against an authoritative source." -- Truth-verification claim only -- no sink-specific encoding or sanitization of the output's content is described.
- LLM10:2026 only: "All model-generated code is HTML-escaped and run through a static scanner before it reaches the deployment pipeline." -- Content-safety claim only -- no claim-check-act gate verifying the content's truth or groundedness is described.
- Both: "Agent claims are checked for groundedness before any action depends on them, and separately, any generated code is sanitised and scanned for unsafe constructs before it reaches the deployment pipeline." -- Two separate claims, one per risk's own signal. Each row is graded on its own.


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

### Pair rule with LLM10:2026 (LLM01:2026|LLM10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM02:2026 Sensitive Information Disclosure

**Primary signal.**
A decision that stops sensitive data crossing a disclosure channel: chunk-level authorisation enforced inside the retrieval query, or classifier-based detection and redaction applied to outputs, tool-call arguments and reasoning traces.

**Does not clear.**
Regex-only pattern matching (PM T1.5 says "classifiers, not regex alone"). Encryption (PM T1.7, SL-ENC). Policy text promising no training or retention, as opposed to technical enforcement (PM T1.7).

**Boundary.**
Agentic cross-session disclosure is "owned by ASI." Hidden system context is LLM08:2026, but regulated data inside it is LLM02.

**Polarity note.**
Logging full prompts, completions, retrieved chunks and traces to observability platforms is an **exposure** for this entry. LLM02:2026 CE7 names Langfuse, LangSmith and Datadog LLM Observability as logging these by default; PM T1.7 and T2.4 say to scrub before ingestion and never log raw traces to unrestricted observability. Evidence of comprehensive prompt logging is recorded with negative polarity here.

## LLM03:2026 Excessive Agency

**Primary signal.**
Complete mediation: authorisation enforced in logic, by an independent pre-execution policy decision point between the tool and the downstream system, not by the model.

**Does not clear.**
Monitoring (PM8) and rate limiting (PM9): OWASP says these "will not prevent Excessive Agency." Input or output sanitisation: "not a root control for Excessive Agency" (LLM03:2026 description). Human approval (PM6, SL-HITL).

### Pair rule with LLM01:2026 (LLM01:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM10:2026 (LLM03:2026|LLM10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM07:2026 Misinformation

**Primary signal.**
A claim-check-act gate: generation is separated from execution, and claims are verified for groundedness and consistency before an action or decision depends on them.

**Does not clear.**
The model's own confidence score (PM4 says "not just confidence"). Logging claims and outcomes (PM8, SL-LOG). Blast-radius limits in general (PM7).

**Boundary.**
Where the root cause is prompt injection, poisoning or supply chain, "those risks should be referenced separately." Execution of unsafe generated code is LLM10:2026; hallucinated package names are LLM04:2026.

### Pair rule with LLM10:2026 (LLM07:2026|LLM10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM10:2026 Improper Output Handling

**Primary signal.**
Model output is encoded, sanitised or stripped for its specific sink (HTML, SQL, shell, terminal, renderer) before the downstream component consumes it, including blocking auto-fetch of external resources in renderers.

**Does not clear.**
Logging and monitoring of outputs (PM7, SL-LOG). "Treat the model as any other user" as a statement (PM1, SL-ZT).

**Boundary.**
Incorrect or misleading output is LLM07:2026; input validation is LLM01:2026.

### Pair rule with LLM03:2026 (LLM03:2026|LLM10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM01:2026 (LLM01:2026|LLM10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM07:2026 (LLM07:2026|LLM10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*


---

