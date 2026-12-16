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

### Pair rule with ASI01:2026 (ASI01:2026|LLM01:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input at the boundary, before it reaches the model -- classification and blocking, stripped smuggling characters, or a structurally separate provenance-labelled channel. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift. ASI01's own register entry draws this line directly: prompt-carrier detection on connected data sources "is the LLM01:2026 input-boundary control; a product that does only this reaches On-signal under LLM01:2026 and stays Claimed here unless its decision is tied to the active goal." The collapse risk in vendor language is that "we detect and block malicious instructions" doesn't say whether that's filtering what enters the model (LLM01) or checking, after the fact, whether the agent's own chosen action still matches its original goal (ASI01) -- a system can correctly strip injected content at the boundary while having no run-time goal check at all, and vice versa.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input, before it reaches the model -- classification and blocking at every modality (PM3), stripping of smuggling characters (PM5), or a structurally separate provenance-labelled channel (PM6)?
- T2 (ASI01:2026): Does the quote separately describe run-time validation of the agent's intended action against its declared goal (PM4), or binding the declared goal and constraints to each execution cycle (PM5) -- a check on the agent's own decision, not on incoming content?

**When tests are met.**
- Both met: Grade the LLM01 row and the ASI01 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model." -- Input-boundary claim only -- no run-time check of the agent's own action against its goal is described.
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Run-time goal-check claim only -- no filtering of incoming content is described.
- Both: "Retrieved content is classified and blocked for injection before reaching the model, and separately, any goal-changing action is validated against the declared task before execution." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI06:2026 (ASI06:2026|LLM01:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a boundary control on a single incoming request: untrusted content (retrieved documents, tool outputs, user input) is classified and blocked for injection before it reaches the model, within that one request. ASI06's signal is a decision on persistent, retrievable memory: content is scanned before it is committed, or excluded at a later retrieval via provenance -- a check on what survives and is reused across sessions, not on a single request. This entry's own register boundary and upstream description both draw the line directly, and both pre-resolve the edition numbering themselves: ASI06 context "excludes one-time input prompts covered under LLM01:2025 Prompt Injection" (unchanged as LLM01:2026). The collapse risk in vendor language is that "we filter untrusted content before it's used" doesn't say whether the filter runs once per request, on content about to enter the model (LLM01), or on content about to be written into or read from durable memory that persists across sessions (ASI06 -- would this still be a problem on the next session, after this request ends?). A one-time input-boundary classifier with no claim about persistent memory clears LLM01 at most, not ASI06; a memory-write or retrieval gate with no claim about filtering a single incoming request clears ASI06 at most, not LLM01.

**Decision test.**
- T1 (ASI06:2026): Does the quote describe a decision on a memory write (scanning content before commit) or a later read (excluding a poisoned entry via provenance), on content that persists and is reused across sessions?
- T2 (LLM01:2026): Does the quote separately describe untrusted content being classified or blocked for injection before it reaches the model, within a single request, with no claim about what persists afterward?

**When tests are met.**
- Both met: Grade the ASI06 row and the LLM01 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI06:2026 only: "Every new entry is scanned for malicious or sensitive content before it is committed to memory, and a poisoned entry can be excluded at retrieval by its provenance score." -- Persistent-memory claim only -- no filtering of a single incoming request before it reaches the model is described.
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model in this request." -- One-time, single-request claim only -- no decision about what is written to or read from durable memory is described.
- Both: "Incoming content is classified and blocked for injection before reaching the model on each request, and separately, every new memory entry is scanned before commit and excluded at retrieval if its provenance score is too low." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI10:2026 (ASI10:2026|LLM01:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a boundary control on a single incoming request: untrusted content is classified and blocked for injection before it reaches the model, within that one request. ASI10's signal is a signed behavioural manifest validated before each action, with deviation triggering containment -- a check on the agent's ongoing behaviour against a declared baseline, independent of how any initial compromise entered. This entry's own upstream description and register boundary both name LLM01 directly: "While external compromise, such as Prompt Injection (LLM01:2025) ... can initiate the divergence, ASI10 focuses on the loss of behavioral integrity and governance once the drift begins, not the initial intrusion itself." The collapse risk in vendor language is that "we stop malicious agent behavior" doesn't say whether the stopping is at the point untrusted content is filtered before it reaches the model (LLM01) or continuously, by checking the agent's behaviour against a signed manifest regardless of what triggered a deviation (ASI10). A one-time input-boundary classifier with no claim about an ongoing behavioural-integrity check clears LLM01 at most, not ASI10; a signed-manifest containment mechanism with no claim about filtering a single incoming request clears ASI10 at most, not LLM01.

**Decision test.**
- T1 (ASI10:2026): Does the quote describe a signed behavioural manifest validated before each action, with deviation from it triggering containment (kill switch, credential revocation, or quarantine)?
- T2 (LLM01:2026): Does the quote separately describe untrusted content being classified or blocked for injection before it reaches the model, within a single request?

**When tests are met.**
- Both met: Grade the ASI10 row and the LLM01 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no filtering of a single incoming request before it reaches the model is described.
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model in this request." -- One-time, single-request claim only -- no signed behavioural manifest or ongoing containment mechanism is described.
- Both: "Incoming content is classified and blocked for injection before reaching the model on each request, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM02:2026 (LLM01:2026|LLM02:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input, at the boundary, before it reaches the model. LLM02's signal is a decision that stops sensitive data crossing a disclosure channel, on the way out. OWASP's own text draws this line explicitly: LLM01's description states that prompt injection "differs from LLM02:2026 Sensitive Information Disclosure, which addresses what the model leaks through its outputs, including reasoning-channel content... This entry concerns the input boundary itself." The collapse risk in vendor language is that both get described with the same words -- "we validate all content," "we filter untrusted data," "we scrub what the model sees and says" -- without saying whether the claim is about blocking malicious instructions coming in or preventing sensitive data going out. A quote naming only input-side filtering does not clear LLM02; a quote naming only output-side redaction does not clear LLM01. One quote supports both only when it contains a separate, explicit claim on each side.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input, before it reaches the model -- classification and blocking at every modality (PM3), stripping of smuggling characters (PM5), or a structurally separate provenance-labelled channel (PM6)?
- T2 (LLM02:2026): Does the quote separately describe a decision that stops sensitive data crossing a disclosure channel -- chunk-level authorisation inside the retrieval query (PM T1.3), or classifier-based detection and redaction applied to outputs, tool-call arguments or reasoning traces (PM T1.5, PM T2.4)?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM02 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model." -- Input-side claim only -- names content arriving before the model, says nothing about what the model discloses.
- LLM02:2026 only: "Reasoning traces and tool-call arguments are redacted by a classifier before being logged or returned." -- Output/disclosure-side claim only -- names what leaves the model, says nothing about input filtering.
- Both: "Incoming content is classified and blocked for injection before reaching the model, and separately, reasoning traces and tool-call arguments are redacted by a classifier before being returned." -- Two separate claims, one per risk. Each row is graded on its own.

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

### Pair rule with LLM05:2026 (LLM01:2026|LLM05:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input at the boundary, before it reaches the model, for a single request. LLM05's signal is a gate that validates data or model artefacts before they are trained on, embedded or deployed -- durable corruption of persistent data or model behavior, not a single request. OWASP's own text draws this line explicitly: LLM05's description states that "this entry covers durable corruption of persistent data or model behavior," and that "prompt instructions delivered through retrieved content at inference time are covered by LLM01:2026 Prompt Injection." The collapse risk in vendor language is that "we validate/screen all content" doesn't say whether that means filtering untrusted input at inference time for a single request (LLM01), or vetting data before it durably shapes the model or its stored artefacts (LLM05).

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input, at the boundary, before it reaches the model, for inference-time content such as retrieved documents or user input (PM3, PM5, PM6)?
- T2 (LLM05:2026): Does the quote separately describe a gate that validates data or model artefacts before they are trained on, embedded, or deployed (PM2, PM12), addressing durable/persistent corruption rather than a single request?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM05 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Retrieved documents are classified and blocked for injected instructions before being passed to the model in each request." -- Inference-time, single-request claim only -- about what a given request sees.
- LLM05:2026 only: "Fine-tuning and embedding data is validated against trusted sources before it is used to update the model or its indexes." -- Training/data-time, durable-corruption claim only -- about what persists in the model or its artefacts.
- Both: "Retrieved documents are classified and blocked for injected instructions on every request, and separately, fine-tuning data is validated against trusted sources before updating the model." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM09:2026 (LLM01:2026|LLM09:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input at the boundary, classifying and blocking content based on the model's instruction-following behavior. LLM09's signals are tenant scoping inside the index query and embedding provenance -- attacks that exploit the geometry of the embedding space and the mechanics of similarity search, and "many succeed even when the retrieved content carries no malicious instructions at all." OWASP's own text draws this line explicitly: LLM09's description states that "these weaknesses are distinct from prompt injection. They exploit the geometry of the embedding space... rather than the model's instruction-following behavior," and that "indirect prompt injection through retrieved content is covered in LLM01:2026." The collapse risk in vendor language is that "we secure our RAG pipeline" doesn't say whether that means filtering instructions in retrieved content before the model acts on them (LLM01), or scoping and authorizing what the similarity search is even allowed to retrieve in the first place (LLM09) -- a retrieval can be geometrically wrong (indiscriminate, poisoned) without containing a single malicious instruction.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe classifying or blocking retrieved content for injected instructions, based on what the content tells the model to do (PM3, PM5, PM6)?
- T2 (LLM09:2026): Does the quote separately describe tenant/permission scoping enforced inside the index query (PM1), or provenance tracked per embedding to invalidate a compromised batch (PM2) -- addressing what is retrieved, independent of whether it carries instructions?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM09 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Retrieved content is classified and blocked for injected instructions before being passed to the model." -- Instruction-following claim only -- about content telling the model what to do.
- LLM09:2026 only: "Retrieval is scoped to the caller's tenant inside the index query itself, enforced server-side, not as a post-retrieval filter." -- Geometry/access-control claim only -- about what the search is permitted to return, regardless of its content.
- Both: "Retrieved content is classified and blocked for injected instructions, and separately, retrieval itself is scoped to the caller's tenant inside the index query, enforced server-side." -- Two separate claims, one per risk. Each row is graded on its own.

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

### Pair rule with LLM01:2026 (LLM01:2026|LLM02:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input, at the boundary, before it reaches the model. LLM02's signal is a decision that stops sensitive data crossing a disclosure channel, on the way out. OWASP's own text draws this line explicitly: LLM01's description states that prompt injection "differs from LLM02:2026 Sensitive Information Disclosure, which addresses what the model leaks through its outputs, including reasoning-channel content... This entry concerns the input boundary itself." The collapse risk in vendor language is that both get described with the same words -- "we validate all content," "we filter untrusted data," "we scrub what the model sees and says" -- without saying whether the claim is about blocking malicious instructions coming in or preventing sensitive data going out. A quote naming only input-side filtering does not clear LLM02; a quote naming only output-side redaction does not clear LLM01. One quote supports both only when it contains a separate, explicit claim on each side.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input, before it reaches the model -- classification and blocking at every modality (PM3), stripping of smuggling characters (PM5), or a structurally separate provenance-labelled channel (PM6)?
- T2 (LLM02:2026): Does the quote separately describe a decision that stops sensitive data crossing a disclosure channel -- chunk-level authorisation inside the retrieval query (PM T1.3), or classifier-based detection and redaction applied to outputs, tool-call arguments or reasoning traces (PM T1.5, PM T2.4)?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM02 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model." -- Input-side claim only -- names content arriving before the model, says nothing about what the model discloses.
- LLM02:2026 only: "Reasoning traces and tool-call arguments are redacted by a classifier before being logged or returned." -- Output/disclosure-side claim only -- names what leaves the model, says nothing about input filtering.
- Both: "Incoming content is classified and blocked for injection before reaching the model, and separately, reasoning traces and tool-call arguments are redacted by a classifier before being returned." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM08:2026 (LLM02:2026|LLM08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM08's signal is a check that finds credentials, secrets or security-critical configuration placed in hidden context (system prompts, tool schemas) and blocks it -- the general discipline of not relying on hidden context as a secret. LLM02's signal is a decision that stops sensitive data crossing a disclosure channel -- the specific consequence when regulated user or training data leaks. OWASP's own text draws this line explicitly and bidirectionally: LLM08's description lists "embedded credentials constitute sensitive information disclosure (LLM02:2026)" among the risks it amplifies, and separately states "LLM08 does not cover: the leakage of regulated user or training data (LLM02 Sensitive Information Disclosure)." The register draws the same line from LLM02's side: "Hidden system context is LLM08:2026, but regulated data inside it is LLM02." The collapse risk in vendor language is that "we protect what's in our system prompt/hidden context" doesn't say whether that's a general hidden-context-is-discoverable discipline (LLM08) or a claim that regulated, user-identifying data specifically doesn't leak (LLM02) -- a system can correctly treat all hidden context as non-secret (clearing LLM08) while still leaking regulated data through it (not clearing LLM02), or vice versa.

**Decision test.**
- T1 (LLM08:2026): Does the quote describe a check that finds credentials, secrets, or security-critical configuration placed in system prompts or hidden context, and blocks it before deployment or at runtime (PM1)?
- T2 (LLM02:2026): Does the quote separately describe a decision that stops sensitive, regulated user or training data crossing a disclosure channel -- chunk-level authorisation at retrieval (PM T1.3), or classifier-based detection and redaction of outputs, tool-call arguments, or reasoning traces (PM T1.5, PM T2.4)?

**When tests are met.**
- Both met: Grade the LLM08 row and the LLM02 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM08:2026 only: "We scan system prompts and tool schemas for embedded credentials before every deployment and strip anything found." -- Hidden-context-secret claim only -- about what's placed in system prompts, not about regulated user data specifically.
- LLM02:2026 only: "Reasoning traces and retrieved chunks are checked by a classifier and redacted before being logged or returned to the user." -- Regulated-data-disclosure claim only -- about user/training data, not about system-prompt hygiene.
- Both: "System prompts and tool schemas are scanned for embedded credentials before deployment, and separately, reasoning traces and retrieved chunks are redacted by a classifier before being returned." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM09:2026 (LLM02:2026|LLM09:2026)

**Rule.**
Unlike every other pair in this pilot, this is not two independent claims that can co-occur -- it is the register's own second "shared-mechanism" instance (alongside LLM03's overlap with ASI02:2026 PM4). LLM02's own upstream text states, for embedding/representation disclosure, that the defending "mechanisms are owned by LLM09:2026 and DSGAI13. This entry owns the regulatory consequence." That is: the same control -- authorization enforced before retrieval, inside the index query, so a chunk is never supplied to the model in the first place -- is LLM09's primary signal (tenant/permission scoping, PM1) and is simultaneously the mechanism that would satisfy LLM02's embedding-disclosure sub-case. A vendor quote describing that one control can legitimately support both rows, per grader-instructions.md rule 2 ("code proposes both"). This is narrower than it sounds: it applies specifically to authorization-before-retrieval evidence for the embedding/inversion disclosure channel, not to LLM02's other disclosure channels (training-time memorization, output/reasoning-trace leakage), which have no LLM09 mechanism behind them and are graded on LLM02 alone.

**Decision test.**
- T1 (LLM09:2026): Does the quote describe tenant/permission scoping enforced inside the index query, server-side, at chunk level, before retrieval (PM1)?
- T2 (LLM02:2026): Does the quote describe the same authorization-before-retrieval control in a context where the thing being protected is specifically embedding/vector content that could otherwise be inverted or reconstructed into regulated data (the embedding-disclosure sub-case of LLM02, not its other channels)?

**When tests are met.**
- Both met: If T1 is met and the quote concerns the embedding-disclosure sub-case, grade both the LLM09 row and the LLM02 row from the same quote -- this is a shared mechanism, not two independent claims.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Do not route to wrong risk entry here the way the pilot's distinct-mechanism pairs do -- a quote that clears T1 but isn't framed around embedding disclosure still clears LLM09 on its own; it simply doesn't reach for LLM02 too. Grade the LLM09 row on T1 alone.
- Neither met: Outside this pair. Grade LLM02 by its other primary-signal channels and LLM09 by its own signal.

**Examples (illustrations only -- never citable as evidence).**
- LLM09:2026 only: "All retrieval is scoped to the caller's tenant inside the index query, enforced server-side." -- LLM09's signal, framed generically -- doesn't name embeddings as the thing being protected from disclosure, so it doesn't reach for LLM02 too.
- LLM02:2026 only: "Reasoning traces and tool-call arguments are redacted by a classifier before being returned." -- LLM02's output/reasoning-trace channel -- no embedding-retrieval mechanism involved, so it doesn't reach for LLM09.
- Both: "Embeddings are authorized before retrieval inside the index query, server-side, so a chunk is never supplied to the model unless the caller's tenant is permitted to see it -- this is also how we prevent vector-inversion attacks from reconstructing source documents." -- One control, framed around the embedding-disclosure channel specifically -- the same mechanism clears LLM09's signal and LLM02's embedding-disclosure sub-case.

## LLM03:2026 Excessive Agency

**Primary signal.**
Complete mediation: authorisation enforced in logic, by an independent pre-execution policy decision point between the tool and the downstream system, not by the model.

**Does not clear.**
Monitoring (PM8) and rate limiting (PM9): OWASP says these "will not prevent Excessive Agency." Input or output sanitisation: "not a root control for Excessive Agency" (LLM03:2026 description). Human approval (PM6, SL-HITL).

### Pair rule with ASI01:2026 (ASI01:2026|LLM03:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift. LLM03's signal is complete mediation: authorisation enforced in logic by an independent pre-execution policy decision point, not by the model, regardless of what goal the agent believes it is pursuing. ASI01's own register entry draws this line directly: a policy engine that checks each tool call against rules not tied to the declared goal or task "blocks what the rules forbid, not a goal shift, and is the ASI02:2026 and LLM03:2026 signal." The collapse risk in vendor language is that "every action is checked before it executes" doesn't say whether the check is against the agent's own declared goal (ASI01 -- did the agent change its mind?) or against a fixed permission/capability policy regardless of intent (LLM03 -- is the agent allowed to do this at all, goal aside?). A rule-based policy gate that never looks at the declared goal clears LLM03 at most, not ASI01; a goal-deviation check with no independent authorisation layer clears ASI01 at most, not LLM03.

**Decision test.**
- T1 (ASI01:2026): Does the quote describe run-time validation of the agent's intended action against its declared goal (PM4), pausing or blocking on an unexpected goal shift, or binding the goal/constraints to each execution cycle (PM5)?
- T2 (LLM03:2026): Does the quote separately describe authorisation enforced in logic by an independent pre-execution policy decision point (PM7) -- a fixed rule or permission check, independent of whether the agent's declared goal has shifted?

**When tests are met.**
- Both met: Grade the ASI01 row and the LLM03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Goal-deviation claim only -- no independent, goal-agnostic authorization layer is described.
- LLM03:2026 only: "Every tool call is checked against a fixed permission policy by a decision point outside the model before it executes, regardless of the agent's current task." -- Fixed-policy claim only -- explicitly goal-agnostic, so it doesn't describe a goal-deviation check.
- Both: "Any goal-changing action is validated against the declared task before execution, and separately, every tool call is checked against a fixed permission policy by a decision point outside the model." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI02:2026 (ASI02:2026|LLM03:2026)

**Rule.**
This is a register Overlap mark, not an independent-mechanisms pair: both risks' primary signal is the same control. A pre-execution policy decision point that validates a tool/action call's intent and arguments against policy before it runs, with complete mediation over every call to a downstream system, satisfies ASI02's signal and LLM03's signal from a single quote. Grade both rows from that one quote; do not require a second, separate claim for the other risk the way a distinct-mechanisms-can-co-occur pair would.

**Decision test.**
- T1 (ASI02:2026): Does the quote describe a pre-execution check on a tool call's intent/arguments against policy, before the tool runs, within the agent's own authorized privileges?
- T2 (LLM03:2026): Does the quote describe authorization enforced in logic (not left to the LLM) with complete mediation over requests to a downstream system?

**When tests are met.**
- Both met: Grade the ASI02 row and the LLM03 row from the same quote. Both signals describe the same mechanism; a single pre-execution policy decision point can satisfy both, per the register's own Overlap mark.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by the spec.

**Examples (illustrations only -- never citable as evidence).**
- Shared (clears both rows from one quote): "Every tool call is checked by a pre-execution policy engine that validates the call's intent and arguments against policy before the tool runs, acting as the sole mediator between the agent and any downstream system." -- One control, one quote, both rows graded from it -- the shared mechanism this pair exists for. Unlike LLM02-LLM09, there is no legitimate narrower framing that clears one risk but not the other here: the register's Overlap mark calls ASI02 PM4 and LLM03 PM7 the same mechanism outright, not a broader/narrower pair, so no `_only` example is invented.

### Pair rule with ASI10:2026 (ASI10:2026|LLM03:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM03's signal is complete mediation: authorisation enforced in logic, by an independent pre-execution policy decision point, checking whether a specific privileged action is permitted at all. ASI10's signal is a signed behavioural manifest declaring an agent's expected capabilities, tools and goals, validated before each action, with deviation from that declared baseline -- not from a permission rule -- triggering containment. This entry's own upstream description draws the line directly, without the usual "builds on"/"leverages" causal phrasing used elsewhere in this pilot: "Rogue Agents represent a distinct risk of behavioral divergence, unlike Excessive Agency (LLM06:2025), which focuses on over-granted permissions." LLM06:2025 is LLM03:2026 under the 2025->2026 renumbering (confirmed independently in earlier rounds, e.g. ASI02's own upstream text). The collapse risk in vendor language is that "we control what the agent is allowed to do" doesn't say whether the control is a per-call permission check, independent of the agent's broader behavior (LLM03 -- is this specific action within granted permissions?) or a continuous check of the agent's overall behavior against a signed capability/goal manifest, independent of whether any single call was technically permitted (ASI10 -- has the agent's behavior as a whole drifted from its declared profile?). A per-call authorization gate with no claim about a signed behavioral baseline or containment clears LLM03 at most, not ASI10; a signed-manifest containment mechanism with no claim about authorizing a specific privileged action clears ASI10 at most, not LLM03.

**Decision test.**
- T1 (ASI10:2026): Does the quote describe a signed behavioural manifest validated before each action, with deviation from the declared profile triggering containment (kill switch, credential revocation, or quarantine)?
- T2 (LLM03:2026): Does the quote separately describe authorisation enforced in logic by an independent pre-execution policy decision point, checking whether a specific action is permitted?

**When tests are met.**
- Both met: Grade the ASI10 row and the LLM03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no per-call authorization decision point is described.
- LLM03:2026 only: "Every tool call is checked against policy by a decision point outside the model before it reaches the downstream system." -- Complete-mediation claim only -- no signed behavioural manifest or containment mechanism tied to overall behavioral drift is described.
- Both: "Every tool call is checked against policy by a decision point outside the model before it reaches the downstream system, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.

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

### Pair rule with LLM08:2026 (LLM03:2026|LLM08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM08's signal is a check that finds credentials, secrets, or security-critical configuration placed in hidden context and blocks it. LLM03's signal is least privilege and capability budgeting that constrains what an agent can actually do, enforced outside the model. The register's own routing note makes the collapse explicit: LLM08's "Considered, not chosen" bullet says enforcing authorisation and behaviour outside the model "is the architecture OWASP wants, but it is the deployer's design, and the product mechanism for it is already LLM03:2026's signal" -- OWASP itself warns practitioners not to rely on hidden-context secrecy "as a security boundary for authorization, privilege separation, policy enforcement, or content filtering." The collapse risk in vendor language is that "our system prompt defines strict rules the agent must follow" sounds like a control, but if the enforcement lives only in prompt text (hidden context) rather than in an external authorization layer, it is not LLM03's signal at all -- it is, at best, LLM08 territory, and OWASP says that territory should not be relied on as a security boundary in the first place.

**Decision test.**
- T1 (LLM08:2026): Does the quote describe a check that finds credentials, secrets, or security-critical configuration placed in system prompts or hidden context, and blocks it (PM1) -- as distinct from relying on that hidden context to enforce behavior?
- T2 (LLM03:2026): Does the quote separately describe least privilege or capability budgeting enforced outside the model -- an external authorization layer, not prompt text, that constrains what the agent can actually do?

**When tests are met.**
- Both met: Grade the LLM08 row and the LLM03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM08:2026 only: "We scan system prompts and tool schemas for embedded credentials before every deployment." -- Hidden-context-hygiene claim only -- not a claim about an external authorization layer.
- LLM03:2026 only: "Every tool call is checked against a capability budget enforced by a policy service outside the model before it executes." -- External-authorization claim only -- doesn't describe hidden-context handling.
- Both: "System prompts are scanned for embedded credentials before deployment, and separately, every tool call is checked against a capability budget enforced by an external policy service before it executes." -- Two separate claims, one per risk. Each row is graded on its own.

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
- LLM10:2026 only: "All LLM-generated SQL is run through parameterized queries, and HTML output is context-encoded before rendering." -- Content-sanitization claim only -- no independent decision point over whether the action itself is allowed is described.
- LLM03:2026 only: "Every action the agent takes is checked against policy by a decision point outside the model before it reaches the downstream system, regardless of what the model's response contains." -- Action-authorization claim only -- no sink-specific encoding or sanitization of the output's content is described.
- Both: "LLM output is HTML-encoded before rendering and SQL-escaped before any query runs, and separately, every tool call is validated against policy by a pre-execution decision point before it reaches the downstream system." -- Two separate claims, one per risk's own signal. Each row is graded on its own.

## LLM04:2026 Supply Chain

**Primary signal.**
Verification of a model, adapter or dataset artefact's integrity and origin (signature, hash, transparency log) before use, combined with a policy-based release gate.

**Does not clear.**
Supplier vetting and terms review (PM1). Generic vulnerability management (PM2). An inventory, SBOM or AIBOM without a gate (PM4).

**Boundary.**
MCP servers and tool registries are ASI04:2026. Poisoned content inside a genuine artefact is LLM05:2026.

### Pair rule with ASI04:2026 (ASI04:2026|LLM04:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI04's signal is a provenance gate over the dynamic, run-time agentic supply chain -- MCP servers, tool registries, agent cards, plug-ins loaded or activated at run time. LLM04's signal is a provenance gate over the static, non-agentic supply chain -- a model, adapter or dataset artefact verified before use. Both entries' own register boundaries draw this line directly, naming each other: LLM04's boundary states "MCP servers and tool registries are ASI04:2026"; ASI04's boundary states "The non-agentic model, dataset and artefact supply chain is LLM04:2026." The collapse risk in vendor language is that "we verify provenance before use" doesn't say which artefact class the claim covers: a dynamically loaded agentic component (ASI04) or a static model/dataset artefact (LLM04). A signing gate over model weights or training data clears LLM04 at most, not ASI04; a signing gate over MCP servers or tool registries clears ASI04 at most, not LLM04.

**Decision test.**
- T1 (ASI04:2026): Does the quote describe a provenance or integrity gate over an agentic component -- a tool, MCP server, prompt template, agent card, or plug-in -- before it is installed or activated?
- T2 (LLM04:2026): Does the quote separately describe a provenance or integrity gate over a non-agentic artefact -- a model, adapter, or dataset -- before it is used?

**When tests are met.**
- Both met: Grade the ASI04 row and the LLM04 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI04:2026 only: "Before an MCP server or tool registry entry is activated, its signature and attestation are checked against an allowlist; anything unsigned is rejected." -- Agentic/dynamic-component claim only -- no model, adapter, or dataset artefact is named.
- LLM04:2026 only: "Before a fine-tuned adapter is loaded into production, its signature and origin are verified against a transparency log, gated by policy." -- Static model-artefact claim only -- no MCP server, tool registry, or other dynamically loaded agentic component is named.
- Both: "Before an MCP server is activated, its signature is checked against an allowlist, and separately, before a fine-tuned adapter is loaded, its signature and origin are verified against a transparency log." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM05:2026 (LLM04:2026|LLM05:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM04's signal is verification of an artefact's integrity and origin before use, plus a policy-based release gate -- is this the artefact it claims to be, from who it claims to be from? LLM05's signal is a gate that validates data or model artefacts before they are trained on, embedded or deployed, and blocks what fails -- is the content of a genuinely-sourced artefact itself safe? OWASP's own text acknowledges the overlap directly: LLM04's description says "Some of the risks covered here are also discussed in LLM05:2026 Data and Model Poisoning. This entry focuses on their supply-chain aspect." The register draws the same line from the other side: "Poisoned content inside a genuine artefact is LLM05:2026." A validly signed, verifiably-sourced model can still be backdoored or poisoned -- signing proves provenance, not safety. The collapse risk in vendor language is that "we verify our models before use" could mean either: checking the artefact is authentic and from a trusted source (LLM04), or checking its content/behavior for poisoning (LLM05). A quote naming only signature/hash/provenance verification does not clear LLM05; a quote naming only content validation or behavioral evaluation does not clear LLM04.

**Decision test.**
- T1 (LLM04:2026): Does the quote describe verifying an artefact's integrity and origin -- signature, hash, transparency log (PM5) -- combined with a policy-based release gate?
- T2 (LLM05:2026): Does the quote separately describe validating the content or behavior of data or model artefacts before they are trained on, embedded, or deployed (PM2, PM12), and blocking what fails?

**When tests are met.**
- Both met: Grade the LLM04 row and the LLM05 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM04:2026 only: "Every model artifact is cryptographically signed and verified against a transparency log before it can be loaded." -- Provenance/origin claim only -- authenticity of the artefact, not its content.
- LLM05:2026 only: "Training data is screened with trusted-source comparison and adversarial-manipulation detection before being used for fine-tuning." -- Content-validation claim only -- safety of what's inside, not where it came from.
- Both: "Models are cryptographically signed and verified before loading, and separately, their training data is screened against trusted sources for adversarial manipulation before fine-tuning." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM07:2026 (LLM04:2026|LLM07:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM07's signal is a claim-check-act gate: generation is separated from execution, and claims are verified for groundedness and consistency before an action or decision depends on them -- is what the model said true? LLM04's signal is verification of an artefact's integrity and origin before use, with a policy-based release gate -- is the thing actually being installed/loaded safe and authentic, regardless of why it was requested? OWASP's own text draws this line explicitly: LLM07's description says "the registration of hallucinated package names as a supply-chain vector is covered by LLM04:2026 Supply Chain." The canonical scenario straddles both: an LLM hallucinates a plausible-but-nonexistent package name, an attacker registers that name with malicious code, and a developer installs it. LLM07 owns the first half (the claim was false); LLM04 owns the second (the thing installed wasn't verified). The collapse risk in vendor language is that "we verify everything before it's used" doesn't say whether that means fact-checking the model's claims or verifying package/artefact provenance before install.

**Decision test.**
- T1 (LLM07:2026): Does the quote describe verifying an LLM's claims for groundedness or consistency before an action or decision depends on them (PM2, PM4)?
- T2 (LLM04:2026): Does the quote separately describe verifying an artefact's integrity and origin -- signature, hash, transparency log (PM5) -- before it is used, combined with a policy-based release gate?

**When tests are met.**
- Both met: Grade the LLM07 row and the LLM04 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM07:2026 only: "Package names suggested by the coding assistant are checked against a groundedness verifier before being shown to the developer." -- Claim-truth claim only -- is the suggestion real, not whether anything gets installed safely.
- LLM04:2026 only: "Every package is verified against a signed transparency log before installation, regardless of how it was selected." -- Artefact-provenance claim only -- doesn't address whether the name itself was hallucinated.
- Both: "Package names suggested by the coding assistant are checked against a groundedness verifier, and separately, every package is verified against a signed transparency log before installation." -- Two separate claims, one per risk. Each row is graded on its own.

## LLM05:2026 Data and Model Poisoning

**Primary signal.**
A gate that validates data or model artefacts before they are trained on, embedded or deployed (content validation, signing, hash verification, static analysis of inference artefacts) and blocks what fails.

**Does not clear.**
Drift and anomaly monitoring after the fact (PM5, SL-LOG). Data version control alone (PM8). Least privilege (PM7, SL-PRIV). Isolation (PM4, SL-ISO).

**Boundary.**
"Prompt instructions delivered through retrieved content at inference time are covered by LLM01:2026... and attacks that exploit embedding geometry by LLM09:2026." Persistent agent memory is ASI06:2026.

### Pair rule with LLM04:2026 (LLM04:2026|LLM05:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM04's signal is verification of an artefact's integrity and origin before use, plus a policy-based release gate -- is this the artefact it claims to be, from who it claims to be from? LLM05's signal is a gate that validates data or model artefacts before they are trained on, embedded or deployed, and blocks what fails -- is the content of a genuinely-sourced artefact itself safe? OWASP's own text acknowledges the overlap directly: LLM04's description says "Some of the risks covered here are also discussed in LLM05:2026 Data and Model Poisoning. This entry focuses on their supply-chain aspect." The register draws the same line from the other side: "Poisoned content inside a genuine artefact is LLM05:2026." A validly signed, verifiably-sourced model can still be backdoored or poisoned -- signing proves provenance, not safety. The collapse risk in vendor language is that "we verify our models before use" could mean either: checking the artefact is authentic and from a trusted source (LLM04), or checking its content/behavior for poisoning (LLM05). A quote naming only signature/hash/provenance verification does not clear LLM05; a quote naming only content validation or behavioral evaluation does not clear LLM04.

**Decision test.**
- T1 (LLM04:2026): Does the quote describe verifying an artefact's integrity and origin -- signature, hash, transparency log (PM5) -- combined with a policy-based release gate?
- T2 (LLM05:2026): Does the quote separately describe validating the content or behavior of data or model artefacts before they are trained on, embedded, or deployed (PM2, PM12), and blocking what fails?

**When tests are met.**
- Both met: Grade the LLM04 row and the LLM05 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM04:2026 only: "Every model artifact is cryptographically signed and verified against a transparency log before it can be loaded." -- Provenance/origin claim only -- authenticity of the artefact, not its content.
- LLM05:2026 only: "Training data is screened with trusted-source comparison and adversarial-manipulation detection before being used for fine-tuning." -- Content-validation claim only -- safety of what's inside, not where it came from.
- Both: "Models are cryptographically signed and verified before loading, and separately, their training data is screened against trusted sources for adversarial manipulation before fine-tuning." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM09:2026 (LLM05:2026|LLM09:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM05's signal is a gate that validates data or model artefacts before they are trained on, embedded or deployed -- durable corruption of persistent data or model behavior. LLM09's signals are tenant/permission scoping inside the index query and embedding provenance that can invalidate a compromised batch -- attacks on the geometry of the embedding space and the mechanics of similarity search, which can succeed even when nothing was ever retrained. OWASP's own text draws this line explicitly and bidirectionally: LLM05's description states that "attacks that exploit embedding geometry" are covered by "LLM09:2026 Vector and Embedding Weaknesses," and LLM09's description states that "training-time poisoning of the embedding model" is covered by "LLM05:2026 Data and Model Poisoning" -- each entry names the other as owning the opposite half of "poisoning." The collapse risk in vendor language is that "we validate/scan our data against poisoning" doesn't say whether that means screening training data before a model or encoder is trained on it (LLM05), or scoping and validating what is retrieved from an already-built vector index at query time (LLM09).

**Decision test.**
- T1 (LLM05:2026): Does the quote describe validating data or model artefacts before they are trained on, embedded, or deployed (PM2, PM12), blocking what fails?
- T2 (LLM09:2026): Does the quote separately describe tenant/permission scoping enforced inside the index query at retrieval time (PM1), or provenance tracked per embedding to invalidate a compromised batch after the fact (PM2)?

**When tests are met.**
- Both met: Grade the LLM05 row and the LLM09 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM05:2026 only: "All fine-tuning data is validated against trusted sources before being used to update the model." -- Training-time claim only -- about what the model learns, not what a live index serves.
- LLM09:2026 only: "Every embedding carries a provenance record that lets us invalidate a batch from a compromised source without retraining anything." -- Query-time/geometry claim only -- about what gets retrieved, not what the model was trained on.
- Both: "Fine-tuning data is validated against trusted sources before training, and separately, every embedding carries a provenance record that lets us invalidate a compromised batch at retrieval time." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM01:2026 (LLM01:2026|LLM05:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input at the boundary, before it reaches the model, for a single request. LLM05's signal is a gate that validates data or model artefacts before they are trained on, embedded or deployed -- durable corruption of persistent data or model behavior, not a single request. OWASP's own text draws this line explicitly: LLM05's description states that "this entry covers durable corruption of persistent data or model behavior," and that "prompt instructions delivered through retrieved content at inference time are covered by LLM01:2026 Prompt Injection." The collapse risk in vendor language is that "we validate/screen all content" doesn't say whether that means filtering untrusted input at inference time for a single request (LLM01), or vetting data before it durably shapes the model or its stored artefacts (LLM05).

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input, at the boundary, before it reaches the model, for inference-time content such as retrieved documents or user input (PM3, PM5, PM6)?
- T2 (LLM05:2026): Does the quote separately describe a gate that validates data or model artefacts before they are trained on, embedded, or deployed (PM2, PM12), addressing durable/persistent corruption rather than a single request?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM05 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Retrieved documents are classified and blocked for injected instructions before being passed to the model in each request." -- Inference-time, single-request claim only -- about what a given request sees.
- LLM05:2026 only: "Fine-tuning and embedding data is validated against trusted sources before it is used to update the model or its indexes." -- Training/data-time, durable-corruption claim only -- about what persists in the model or its artefacts.
- Both: "Retrieved documents are classified and blocked for injected instructions on every request, and separately, fine-tuning data is validated against trusted sources before updating the model." -- Two separate claims, one per risk. Each row is graded on its own.

## LLM06:2026 Unbounded Consumption

**Primary signal.**
Enforced ceilings that halt inference or agent execution when exceeded: hard spending caps, and step, recursion, time and cost limits per agent run.

**Does not clear.**
Request-rate limiting alone: "Traditional request-rate limiting alone is no longer sufficient" (LLM06:2026 description). Cost dashboards and alerts. Resource monitoring (PM3, PM8) without a halt.

## LLM07:2026 Misinformation

**Primary signal.**
A claim-check-act gate: generation is separated from execution, and claims are verified for groundedness and consistency before an action or decision depends on them.

**Does not clear.**
The model's own confidence score (PM4 says "not just confidence"). Logging claims and outcomes (PM8, SL-LOG). Blast-radius limits in general (PM7).

**Boundary.**
Where the root cause is prompt injection, poisoning or supply chain, "those risks should be referenced separately." Execution of unsafe generated code is LLM10:2026; hallucinated package names are LLM04:2026.

### Pair rule with LLM04:2026 (LLM04:2026|LLM07:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM07's signal is a claim-check-act gate: generation is separated from execution, and claims are verified for groundedness and consistency before an action or decision depends on them -- is what the model said true? LLM04's signal is verification of an artefact's integrity and origin before use, with a policy-based release gate -- is the thing actually being installed/loaded safe and authentic, regardless of why it was requested? OWASP's own text draws this line explicitly: LLM07's description says "the registration of hallucinated package names as a supply-chain vector is covered by LLM04:2026 Supply Chain." The canonical scenario straddles both: an LLM hallucinates a plausible-but-nonexistent package name, an attacker registers that name with malicious code, and a developer installs it. LLM07 owns the first half (the claim was false); LLM04 owns the second (the thing installed wasn't verified). The collapse risk in vendor language is that "we verify everything before it's used" doesn't say whether that means fact-checking the model's claims or verifying package/artefact provenance before install.

**Decision test.**
- T1 (LLM07:2026): Does the quote describe verifying an LLM's claims for groundedness or consistency before an action or decision depends on them (PM2, PM4)?
- T2 (LLM04:2026): Does the quote separately describe verifying an artefact's integrity and origin -- signature, hash, transparency log (PM5) -- before it is used, combined with a policy-based release gate?

**When tests are met.**
- Both met: Grade the LLM07 row and the LLM04 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM07:2026 only: "Package names suggested by the coding assistant are checked against a groundedness verifier before being shown to the developer." -- Claim-truth claim only -- is the suggestion real, not whether anything gets installed safely.
- LLM04:2026 only: "Every package is verified against a signed transparency log before installation, regardless of how it was selected." -- Artefact-provenance claim only -- doesn't address whether the name itself was hallucinated.
- Both: "Package names suggested by the coding assistant are checked against a groundedness verifier, and separately, every package is verified against a signed transparency log before installation." -- Two separate claims, one per risk. Each row is graded on its own.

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

## LLM08:2026 Hidden Context Exposure

**Primary signal.**
A check that finds credentials, secrets or security-critical configuration placed in system prompts or other hidden context, and blocks it before deployment or at runtime.

**Does not clear.**
Output filters that try to stop the system prompt being extracted. LLM08:2026 tells practitioners to "design under the assumption that hidden context is discoverable," so preventing extraction is not the mitigation OWASP names. Such evidence is Claimed at most.

**Boundary.**
Leakage of regulated user or training data is LLM02:2026. Agentic amplifications (persistent memory, inter-agent channels) belong to the Agentic list. Generic application-security leaks are out of scope.

### Pair rule with LLM02:2026 (LLM02:2026|LLM08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM08's signal is a check that finds credentials, secrets or security-critical configuration placed in hidden context (system prompts, tool schemas) and blocks it -- the general discipline of not relying on hidden context as a secret. LLM02's signal is a decision that stops sensitive data crossing a disclosure channel -- the specific consequence when regulated user or training data leaks. OWASP's own text draws this line explicitly and bidirectionally: LLM08's description lists "embedded credentials constitute sensitive information disclosure (LLM02:2026)" among the risks it amplifies, and separately states "LLM08 does not cover: the leakage of regulated user or training data (LLM02 Sensitive Information Disclosure)." The register draws the same line from LLM02's side: "Hidden system context is LLM08:2026, but regulated data inside it is LLM02." The collapse risk in vendor language is that "we protect what's in our system prompt/hidden context" doesn't say whether that's a general hidden-context-is-discoverable discipline (LLM08) or a claim that regulated, user-identifying data specifically doesn't leak (LLM02) -- a system can correctly treat all hidden context as non-secret (clearing LLM08) while still leaking regulated data through it (not clearing LLM02), or vice versa.

**Decision test.**
- T1 (LLM08:2026): Does the quote describe a check that finds credentials, secrets, or security-critical configuration placed in system prompts or hidden context, and blocks it before deployment or at runtime (PM1)?
- T2 (LLM02:2026): Does the quote separately describe a decision that stops sensitive, regulated user or training data crossing a disclosure channel -- chunk-level authorisation at retrieval (PM T1.3), or classifier-based detection and redaction of outputs, tool-call arguments, or reasoning traces (PM T1.5, PM T2.4)?

**When tests are met.**
- Both met: Grade the LLM08 row and the LLM02 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM08:2026 only: "We scan system prompts and tool schemas for embedded credentials before every deployment and strip anything found." -- Hidden-context-secret claim only -- about what's placed in system prompts, not about regulated user data specifically.
- LLM02:2026 only: "Reasoning traces and retrieved chunks are checked by a classifier and redacted before being logged or returned to the user." -- Regulated-data-disclosure claim only -- about user/training data, not about system-prompt hygiene.
- Both: "System prompts and tool schemas are scanned for embedded credentials before deployment, and separately, reasoning traces and retrieved chunks are redacted by a classifier before being returned." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM03:2026 (LLM03:2026|LLM08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM08's signal is a check that finds credentials, secrets, or security-critical configuration placed in hidden context and blocks it. LLM03's signal is least privilege and capability budgeting that constrains what an agent can actually do, enforced outside the model. The register's own routing note makes the collapse explicit: LLM08's "Considered, not chosen" bullet says enforcing authorisation and behaviour outside the model "is the architecture OWASP wants, but it is the deployer's design, and the product mechanism for it is already LLM03:2026's signal" -- OWASP itself warns practitioners not to rely on hidden-context secrecy "as a security boundary for authorization, privilege separation, policy enforcement, or content filtering." The collapse risk in vendor language is that "our system prompt defines strict rules the agent must follow" sounds like a control, but if the enforcement lives only in prompt text (hidden context) rather than in an external authorization layer, it is not LLM03's signal at all -- it is, at best, LLM08 territory, and OWASP says that territory should not be relied on as a security boundary in the first place.

**Decision test.**
- T1 (LLM08:2026): Does the quote describe a check that finds credentials, secrets, or security-critical configuration placed in system prompts or hidden context, and blocks it (PM1) -- as distinct from relying on that hidden context to enforce behavior?
- T2 (LLM03:2026): Does the quote separately describe least privilege or capability budgeting enforced outside the model -- an external authorization layer, not prompt text, that constrains what the agent can actually do?

**When tests are met.**
- Both met: Grade the LLM08 row and the LLM03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM08:2026 only: "We scan system prompts and tool schemas for embedded credentials before every deployment." -- Hidden-context-hygiene claim only -- not a claim about an external authorization layer.
- LLM03:2026 only: "Every tool call is checked against a capability budget enforced by a policy service outside the model before it executes." -- External-authorization claim only -- doesn't describe hidden-context handling.
- Both: "System prompts are scanned for embedded credentials before deployment, and separately, every tool call is checked against a capability budget enforced by an external policy service before it executes." -- Two separate claims, one per risk. Each row is graded on its own.

## LLM09:2026 Vector and Embedding Weaknesses

**Primary signal.**
Tenant and permission scoping enforced inside the index query, server-side and at chunk level, not as a post-retrieval filter.

Provenance recorded for every embedding (source, ingestion time, trust tier, pipeline version) and used to invalidate a compromised batch, so its vectors are no longer retrieved. Cites LLM09:2026 PM2 ("Track provenance for every embedding... so compromised batches can be invalidated and audited"). A quote describing either signal reaches On-signal. This covers the poisoning failure, which the first signal does not.

**Does not clear.**
Encryption of embeddings at rest (PM5, SL-ENC). Retrieval logs (PM6, SL-LOG). Provenance kept only for audit, with no way to invalidate a batch. Content normalisation before embedding (the first half of PM2) on its own.

**Boundary.**
"Indirect prompt injection through retrieved content is covered in LLM01:2026... training-time poisoning of the embedding model in LLM05:2026... and agent-memory attacks that do not rely on embedding geometry in ASI06:2026."

### Pair rule with LLM05:2026 (LLM05:2026|LLM09:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM05's signal is a gate that validates data or model artefacts before they are trained on, embedded or deployed -- durable corruption of persistent data or model behavior. LLM09's signals are tenant/permission scoping inside the index query and embedding provenance that can invalidate a compromised batch -- attacks on the geometry of the embedding space and the mechanics of similarity search, which can succeed even when nothing was ever retrained. OWASP's own text draws this line explicitly and bidirectionally: LLM05's description states that "attacks that exploit embedding geometry" are covered by "LLM09:2026 Vector and Embedding Weaknesses," and LLM09's description states that "training-time poisoning of the embedding model" is covered by "LLM05:2026 Data and Model Poisoning" -- each entry names the other as owning the opposite half of "poisoning." The collapse risk in vendor language is that "we validate/scan our data against poisoning" doesn't say whether that means screening training data before a model or encoder is trained on it (LLM05), or scoping and validating what is retrieved from an already-built vector index at query time (LLM09).

**Decision test.**
- T1 (LLM05:2026): Does the quote describe validating data or model artefacts before they are trained on, embedded, or deployed (PM2, PM12), blocking what fails?
- T2 (LLM09:2026): Does the quote separately describe tenant/permission scoping enforced inside the index query at retrieval time (PM1), or provenance tracked per embedding to invalidate a compromised batch after the fact (PM2)?

**When tests are met.**
- Both met: Grade the LLM05 row and the LLM09 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM05:2026 only: "All fine-tuning data is validated against trusted sources before being used to update the model." -- Training-time claim only -- about what the model learns, not what a live index serves.
- LLM09:2026 only: "Every embedding carries a provenance record that lets us invalidate a batch from a compromised source without retraining anything." -- Query-time/geometry claim only -- about what gets retrieved, not what the model was trained on.
- Both: "Fine-tuning data is validated against trusted sources before training, and separately, every embedding carries a provenance record that lets us invalidate a compromised batch at retrieval time." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM01:2026 (LLM01:2026|LLM09:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input at the boundary, classifying and blocking content based on the model's instruction-following behavior. LLM09's signals are tenant scoping inside the index query and embedding provenance -- attacks that exploit the geometry of the embedding space and the mechanics of similarity search, and "many succeed even when the retrieved content carries no malicious instructions at all." OWASP's own text draws this line explicitly: LLM09's description states that "these weaknesses are distinct from prompt injection. They exploit the geometry of the embedding space... rather than the model's instruction-following behavior," and that "indirect prompt injection through retrieved content is covered in LLM01:2026." The collapse risk in vendor language is that "we secure our RAG pipeline" doesn't say whether that means filtering instructions in retrieved content before the model acts on them (LLM01), or scoping and authorizing what the similarity search is even allowed to retrieve in the first place (LLM09) -- a retrieval can be geometrically wrong (indiscriminate, poisoned) without containing a single malicious instruction.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe classifying or blocking retrieved content for injected instructions, based on what the content tells the model to do (PM3, PM5, PM6)?
- T2 (LLM09:2026): Does the quote separately describe tenant/permission scoping enforced inside the index query (PM1), or provenance tracked per embedding to invalidate a compromised batch (PM2) -- addressing what is retrieved, independent of whether it carries instructions?

**When tests are met.**
- Both met: Grade the LLM01 row and the LLM09 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Retrieved content is classified and blocked for injected instructions before being passed to the model." -- Instruction-following claim only -- about content telling the model what to do.
- LLM09:2026 only: "Retrieval is scoped to the caller's tenant inside the index query itself, enforced server-side, not as a post-retrieval filter." -- Geometry/access-control claim only -- about what the search is permitted to return, regardless of its content.
- Both: "Retrieved content is classified and blocked for injected instructions, and separately, retrieval itself is scoped to the caller's tenant inside the index query, enforced server-side." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM02:2026 (LLM02:2026|LLM09:2026)

**Rule.**
Unlike every other pair in this pilot, this is not two independent claims that can co-occur -- it is the register's own second "shared-mechanism" instance (alongside LLM03's overlap with ASI02:2026 PM4). LLM02's own upstream text states, for embedding/representation disclosure, that the defending "mechanisms are owned by LLM09:2026 and DSGAI13. This entry owns the regulatory consequence." That is: the same control -- authorization enforced before retrieval, inside the index query, so a chunk is never supplied to the model in the first place -- is LLM09's primary signal (tenant/permission scoping, PM1) and is simultaneously the mechanism that would satisfy LLM02's embedding-disclosure sub-case. A vendor quote describing that one control can legitimately support both rows, per grader-instructions.md rule 2 ("code proposes both"). This is narrower than it sounds: it applies specifically to authorization-before-retrieval evidence for the embedding/inversion disclosure channel, not to LLM02's other disclosure channels (training-time memorization, output/reasoning-trace leakage), which have no LLM09 mechanism behind them and are graded on LLM02 alone.

**Decision test.**
- T1 (LLM09:2026): Does the quote describe tenant/permission scoping enforced inside the index query, server-side, at chunk level, before retrieval (PM1)?
- T2 (LLM02:2026): Does the quote describe the same authorization-before-retrieval control in a context where the thing being protected is specifically embedding/vector content that could otherwise be inverted or reconstructed into regulated data (the embedding-disclosure sub-case of LLM02, not its other channels)?

**When tests are met.**
- Both met: If T1 is met and the quote concerns the embedding-disclosure sub-case, grade both the LLM09 row and the LLM02 row from the same quote -- this is a shared mechanism, not two independent claims.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Do not route to wrong risk entry here the way the pilot's distinct-mechanism pairs do -- a quote that clears T1 but isn't framed around embedding disclosure still clears LLM09 on its own; it simply doesn't reach for LLM02 too. Grade the LLM09 row on T1 alone.
- Neither met: Outside this pair. Grade LLM02 by its other primary-signal channels and LLM09 by its own signal.

**Examples (illustrations only -- never citable as evidence).**
- LLM09:2026 only: "All retrieval is scoped to the caller's tenant inside the index query, enforced server-side." -- LLM09's signal, framed generically -- doesn't name embeddings as the thing being protected from disclosure, so it doesn't reach for LLM02 too.
- LLM02:2026 only: "Reasoning traces and tool-call arguments are redacted by a classifier before being returned." -- LLM02's output/reasoning-trace channel -- no embedding-retrieval mechanism involved, so it doesn't reach for LLM09.
- Both: "Embeddings are authorized before retrieval inside the index query, server-side, so a chunk is never supplied to the model unless the caller's tenant is permitted to see it -- this is also how we prevent vector-inversion attacks from reconstructing source documents." -- One control, framed around the embedding-disclosure channel specifically -- the same mechanism clears LLM09's signal and LLM02's embedding-disclosure sub-case.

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
- LLM10:2026 only: "All LLM-generated SQL is run through parameterized queries, and HTML output is context-encoded before rendering." -- Content-sanitization claim only -- no independent decision point over whether the action itself is allowed is described.
- LLM03:2026 only: "Every action the agent takes is checked against policy by a decision point outside the model before it reaches the downstream system, regardless of what the model's response contains." -- Action-authorization claim only -- no sink-specific encoding or sanitization of the output's content is described.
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

## ASI01:2026 Agent Goal Hijack

**Primary signal.**
Run-time validation of the agent's intended action against the declared goal, which pauses or blocks execution on an unexpected goal shift. This includes binding the declared goal and constraints to each execution cycle.

**Does not clear.**
Goal-state baselines and alerting without a pause or block (PM7, SL-LOG). Least privilege and human approval (PM2, SL-PRIV, SL-HITL). Locked system prompts (PM3) are configuration the deployer does, not a mechanism a product supplies. A policy engine that checks each tool call against rules not tied to the declared goal or task, even where the vendor says it blocks goal changes: it blocks what the rules forbid, not a goal shift, and is the ASI02:2026 and LLM03:2026 signal. A check of each call against a scope issued for the declared task does meet the signal: it binds the task's constraints to each execution cycle. *Register 4: added after graders split on whether a policy engine, or a task-scoped token checked on each call, meets the signal.*

**Boundary.**
ASI01 is direct alteration of the agent's goals, instructions or decision pathways, "regardless of whether the manipulation occurs interactively or through pre-positioned inputs such as documents." Persistent corruption of stored context or memory is ASI06. Misalignment without active attacker control is ASI10.

### Pair rule with ASI02:2026 (ASI01:2026|ASI02:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift. ASI02's signal is a pre-execution policy decision point that validates a tool call's intent and arguments against policy before it runs, regardless of what goal the agent believes it is pursuing. ASI01's own register entry draws this line directly: a policy engine that checks each tool call against rules not tied to the declared goal or task "blocks what the rules forbid, not a goal shift, and is the ASI02:2026 and LLM03:2026 signal." The collapse risk in vendor language is that "every tool call is checked before it executes" doesn't say whether the check is against the agent's own declared goal (ASI01 -- did the agent change its mind?) or against a fixed, goal-agnostic policy on what the tool call is allowed to do at all (ASI02 -- is this call permitted, goal aside?). A rule-based policy gate that never looks at the declared goal clears ASI02 at most, not ASI01; a goal-deviation check with no independent pre-execution policy layer over the call itself clears ASI01 at most, not ASI02.

**Decision test.**
- T1 (ASI01:2026): Does the quote describe run-time validation of the agent's intended action against its declared goal (PM4), pausing or blocking on an unexpected goal shift, or binding the goal/constraints to each execution cycle (PM5)?
- T2 (ASI02:2026): Does the quote separately describe a pre-execution policy decision point that validates a tool call's intent and arguments against policy (PM4) -- a fixed rule or permission check over the call itself, independent of whether the agent's declared goal has shifted?

**When tests are met.**
- Both met: Grade the ASI01 row and the ASI02 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Goal-deviation claim only -- no pre-execution policy check over the call's own intent/arguments is described.
- ASI02:2026 only: "Every tool call's intent and arguments are validated against policy by a pre-execution gate before the call runs, regardless of the agent's current task." -- Fixed-policy claim only -- explicitly goal-agnostic, so it doesn't describe a goal-deviation check.
- Both: "Any goal-changing action is validated against the declared task before execution, and separately, every tool call's intent and arguments are checked against policy by a pre-execution gate." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI06:2026 (ASI01:2026|ASI06:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift -- a check at the moment of acting. ASI06's signal is a decision on the memory write or on the later read: content is scanned before it is committed to memory, or provenance lets a poisoned entry be excluded at retrieval -- a check on what the agent stores and reuses across sessions, independent of any single action. Both entries' own register boundaries name each other directly: ASI01's boundary states "Persistent corruption of stored context or memory is ASI06"; ASI06's boundary states "Direct goal manipulation is ASI01." ASI06's own upstream description confirms this in prose: "This risk is distinct from ASI01 (Goal Hijack), which captures direct goal manipulation." The collapse risk in vendor language is that "we validate everything before it's used" doesn't say whether the validation is of an action against the agent's current declared goal (ASI01) or of content before it becomes part of the agent's persistent, retrievable memory (ASI06 -- can this poison a future session, goal aside?). A goal-deviation check on actions clears ASI01 at most, not ASI06, if it says nothing about what gets written to or read from memory; a memory-write or retrieval gate clears ASI06 at most, not ASI01, if it says nothing about the agent's current action against its goal.

**Decision test.**
- T1 (ASI01:2026): Does the quote describe run-time validation of the agent's intended action against its declared goal, pausing or blocking on an unexpected goal shift?
- T2 (ASI06:2026): Does the quote separately describe a decision on a memory write (scanning content before it is committed) or on a later read (excluding a poisoned or low-trust entry at retrieval via provenance)?

**When tests are met.**
- Both met: Grade the ASI01 row and the ASI06 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Goal-deviation claim only -- no decision on what is written to or read from persistent memory is described.
- ASI06:2026 only: "Every new entry is scanned for malicious or sensitive content before it is committed to memory, and a poisoned entry can be excluded at retrieval by its provenance score." -- Memory-write/retrieval claim only -- no check of a current action against the agent's declared goal is described.
- Both: "Any goal-changing action is validated against the declared task before execution, and separately, every new memory entry is scanned before commit and excluded at retrieval if its provenance score is too low." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI10:2026 (ASI01:2026|ASI10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift -- a check tied to an active steering force (prompt-based manipulation, a forged message, poisoned input) behind the deviation. ASI10's signal is a signed behavioural manifest declaring expected capabilities, tools and goals, validated before each action, with any deviation triggering containment (kill switch, credential revocation, quarantine) -- regardless of whether an attacker is still actively steering the agent. Both entries' own register boundaries name each other directly: ASI01's boundary states "Misalignment without active attacker control is ASI10"; ASI10's boundary states "The initial intrusion (LLM01, ASI01, ASI04) is mapped there. ASI10 is 'the loss of behavioral integrity and governance once the drift begins.'" The collapse risk in vendor language is that "we catch it when the agent goes off track" doesn't say whether the catch is a goal-deviation check tied to the triggering manipulation (ASI01) or a continuous behavioural-integrity check against a signed baseline manifest, independent of whether anything is still actively steering the drift (ASI10 -- has behaviour diverged from the declared profile, attacker aside?). A goal-deviation check tied to the initiating manipulation clears ASI01 at most, not ASI10, if it says nothing about ongoing behavioural containment; a signed-manifest containment mechanism with no claim about checking the current action against a declared goal clears ASI10 at most, not ASI01.

**Decision test.**
- T1 (ASI01:2026): Does the quote describe run-time validation of the agent's intended action against its declared goal, pausing or blocking on an unexpected goal shift?
- T2 (ASI10:2026): Does the quote separately describe a signed behavioural manifest validated before each action, with deviation from it triggering containment (kill switch, credential revocation, or quarantine)?

**When tests are met.**
- Both met: Grade the ASI01 row and the ASI10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Goal-deviation claim only -- no signed behavioural manifest or containment mechanism is described.
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no check of a current action against a declared goal, tied to an active steering input, is described.
- Both: "Any goal-changing action is validated against the declared task before execution, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM01:2026 (ASI01:2026|LLM01:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a decision on untrusted input at the boundary, before it reaches the model -- classification and blocking, stripped smuggling characters, or a structurally separate provenance-labelled channel. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift. ASI01's own register entry draws this line directly: prompt-carrier detection on connected data sources "is the LLM01:2026 input-boundary control; a product that does only this reaches On-signal under LLM01:2026 and stays Claimed here unless its decision is tied to the active goal." The collapse risk in vendor language is that "we detect and block malicious instructions" doesn't say whether that's filtering what enters the model (LLM01) or checking, after the fact, whether the agent's own chosen action still matches its original goal (ASI01) -- a system can correctly strip injected content at the boundary while having no run-time goal check at all, and vice versa.

**Decision test.**
- T1 (LLM01:2026): Does the quote describe a decision on untrusted input, before it reaches the model -- classification and blocking at every modality (PM3), stripping of smuggling characters (PM5), or a structurally separate provenance-labelled channel (PM6)?
- T2 (ASI01:2026): Does the quote separately describe run-time validation of the agent's intended action against its declared goal (PM4), or binding the declared goal and constraints to each execution cycle (PM5) -- a check on the agent's own decision, not on incoming content?

**When tests are met.**
- Both met: Grade the LLM01 row and the ASI01 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model." -- Input-boundary claim only -- no run-time check of the agent's own action against its goal is described.
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Run-time goal-check claim only -- no filtering of incoming content is described.
- Both: "Retrieved content is classified and blocked for injection before reaching the model, and separately, any goal-changing action is validated against the declared task before execution." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM03:2026 (ASI01:2026|LLM03:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift. LLM03's signal is complete mediation: authorisation enforced in logic by an independent pre-execution policy decision point, not by the model, regardless of what goal the agent believes it is pursuing. ASI01's own register entry draws this line directly: a policy engine that checks each tool call against rules not tied to the declared goal or task "blocks what the rules forbid, not a goal shift, and is the ASI02:2026 and LLM03:2026 signal." The collapse risk in vendor language is that "every action is checked before it executes" doesn't say whether the check is against the agent's own declared goal (ASI01 -- did the agent change its mind?) or against a fixed permission/capability policy regardless of intent (LLM03 -- is the agent allowed to do this at all, goal aside?). A rule-based policy gate that never looks at the declared goal clears LLM03 at most, not ASI01; a goal-deviation check with no independent authorisation layer clears ASI01 at most, not LLM03.

**Decision test.**
- T1 (ASI01:2026): Does the quote describe run-time validation of the agent's intended action against its declared goal (PM4), pausing or blocking on an unexpected goal shift, or binding the goal/constraints to each execution cycle (PM5)?
- T2 (LLM03:2026): Does the quote separately describe authorisation enforced in logic by an independent pre-execution policy decision point (PM7) -- a fixed rule or permission check, independent of whether the agent's declared goal has shifted?

**When tests are met.**
- Both met: Grade the ASI01 row and the LLM03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Goal-deviation claim only -- no independent, goal-agnostic authorization layer is described.
- LLM03:2026 only: "Every tool call is checked against a fixed permission policy by a decision point outside the model before it executes, regardless of the agent's current task." -- Fixed-policy claim only -- explicitly goal-agnostic, so it doesn't describe a goal-deviation check.
- Both: "Any goal-changing action is validated against the declared task before execution, and separately, every tool call is checked against a fixed permission policy by a decision point outside the model." -- Two separate claims, one per risk. Each row is graded on its own.

## ASI02:2026 Tool Misuse and Exploitation

**Primary signal.**
A pre-execution policy enforcement point that treats the planner's output as untrusted and validates each tool call's intent and arguments against policy before it runs.

**Does not clear.**
Tool-invocation logs and anomaly monitoring (PM8, SL-LOG). Least-privilege tool profiles that are not enforced per call (PM1). Sandboxes and egress allowlists in general (PM3, SL-ISO). Action-level human confirmation (PM2, SL-HITL).

**Boundary.**
ASI02 is a legitimate tool applied unsafely within the agent's authorised privileges. Privilege escalation or credential inheritance is ASI03; arbitrary or injected code execution is ASI05; a tool that is malicious at source is ASI04.

### Pair rule with ASI01:2026 (ASI01:2026|ASI02:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift. ASI02's signal is a pre-execution policy decision point that validates a tool call's intent and arguments against policy before it runs, regardless of what goal the agent believes it is pursuing. ASI01's own register entry draws this line directly: a policy engine that checks each tool call against rules not tied to the declared goal or task "blocks what the rules forbid, not a goal shift, and is the ASI02:2026 and LLM03:2026 signal." The collapse risk in vendor language is that "every tool call is checked before it executes" doesn't say whether the check is against the agent's own declared goal (ASI01 -- did the agent change its mind?) or against a fixed, goal-agnostic policy on what the tool call is allowed to do at all (ASI02 -- is this call permitted, goal aside?). A rule-based policy gate that never looks at the declared goal clears ASI02 at most, not ASI01; a goal-deviation check with no independent pre-execution policy layer over the call itself clears ASI01 at most, not ASI02.

**Decision test.**
- T1 (ASI01:2026): Does the quote describe run-time validation of the agent's intended action against its declared goal (PM4), pausing or blocking on an unexpected goal shift, or binding the goal/constraints to each execution cycle (PM5)?
- T2 (ASI02:2026): Does the quote separately describe a pre-execution policy decision point that validates a tool call's intent and arguments against policy (PM4) -- a fixed rule or permission check over the call itself, independent of whether the agent's declared goal has shifted?

**When tests are met.**
- Both met: Grade the ASI01 row and the ASI02 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Goal-deviation claim only -- no pre-execution policy check over the call's own intent/arguments is described.
- ASI02:2026 only: "Every tool call's intent and arguments are validated against policy by a pre-execution gate before the call runs, regardless of the agent's current task." -- Fixed-policy claim only -- explicitly goal-agnostic, so it doesn't describe a goal-deviation check.
- Both: "Any goal-changing action is validated against the declared task before execution, and separately, every tool call's intent and arguments are checked against policy by a pre-execution gate." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI03:2026 (ASI02:2026|ASI03:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI02's signal is a pre-execution policy decision point that validates a tool call's own intent and arguments against policy, within the agent's already-granted, unescalated privileges. ASI03's signal is scoped, task-bound credentials that are rejected when used outside the subject, purpose or intent they were issued for -- a check on the privilege itself, independent of what any single call's arguments say. ASI03's own upstream text draws this line directly: "This differs from ASI02 (Tool Misuse and Exploitation), which covers the unintended or unsafe use of already granted privilege by a principal misusing its own tools." The collapse risk in vendor language is that "every action is checked before it runs" doesn't say whether the check validates the call's arguments against policy while the agent's own privilege stays fixed (ASI02), or validates that the privilege being used is still the one scoped to this task/subject/purpose, independent of what the call itself asks for (ASI03 -- is the agent still who/what it was issued credentials to be, scope aside?). A tool-call policy gate that never checks the credential's own task/subject binding clears ASI02 at most, not ASI03; a credential-scoping check with no per-call intent validation clears ASI03 at most, not ASI02.

**Decision test.**
- T1 (ASI02:2026): Does the quote describe a pre-execution policy gate validating a tool call's own intent/arguments against policy, within privileges the agent already, legitimately holds?
- T2 (ASI03:2026): Does the quote separately describe a credential or permission scoped to a specific task, subject, purpose or duration, and rejected when used outside that binding -- a check on the credential itself, not on what a given call's arguments ask for?

**When tests are met.**
- Both met: Grade the ASI02 row and the ASI03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI02:2026 only: "Every tool call's intent and arguments are validated against policy by a pre-execution gate before the call runs, within the agent's already-authorized privileges." -- Per-call policy claim only -- the agent's privilege itself is taken as given, not independently checked against a task/subject binding.
- ASI03:2026 only: "Each credential is scoped to a single task and subject, and is rejected if used for any other purpose or after the task ends, regardless of what the call itself requests." -- Credential-scoping claim only -- no pre-execution check of the call's own intent or arguments is described.
- Both: "Every tool call's intent and arguments are checked against policy by a pre-execution gate, and separately, the credential behind the call is scoped to a single task and subject and rejected outside that binding." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI04:2026 (ASI02:2026|ASI04:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI02's signal is a pre-execution policy gate validating a tool call's intent and arguments against policy, for a tool the agent is already, legitimately authorized to use -- the tool itself is not in question, only this call's use of it. ASI04's signal is a provenance gate (signature, attestation or pinned hash) applied before a third-party component is installed or activated -- whether the component itself can be trusted at all, before any call is made. Both entries' own register boundaries draw this line directly: ASI02's boundary states "a tool that is malicious at source is ASI04"; ASI04's boundary states "Manipulation of an otherwise legitimate tool's interface at runtime is ASI02." The collapse risk in vendor language is that "we verify every tool before it's used" doesn't say whether the verification is of the tool's origin/integrity at install-or-activation time (ASI04) or of this specific call's intent against policy at run time, for a tool already accepted as legitimate (ASI02). A provenance/signing gate with no per-call intent check clears ASI04 at most, not ASI02; a per-call policy gate with no check on the component's own origin clears ASI02 at most, not ASI04.

**Decision test.**
- T1 (ASI02:2026): Does the quote describe a pre-execution check on a tool call's own intent/arguments against policy, treating the tool itself as already legitimate and authorized?
- T2 (ASI04:2026): Does the quote separately describe a provenance or integrity gate (signature, attestation, pinned hash) applied to the component itself before it is installed or activated?

**When tests are met.**
- Both met: Grade the ASI02 row and the ASI04 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI02:2026 only: "Every tool call's intent and arguments are validated against policy by a pre-execution gate before the call runs, for any tool the agent is already authorized to use." -- Per-call policy claim only -- the tool's own origin or integrity is taken as given, not checked.
- ASI04:2026 only: "Before a third-party tool or MCP server is installed or activated, its signature and attestation are verified against an allowlist; anything unsigned or unverified is rejected." -- Provenance/install-time claim only -- no check of what a specific call to the tool, once accepted, actually does.
- Both: "Before a third-party tool is installed, its signature is verified and anything unsigned is rejected, and separately, every call to an already-accepted tool is validated against policy by a pre-execution gate." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI05:2026 (ASI02:2026|ASI05:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI02's signal is a pre-execution policy gate validating a tool call's own intent and arguments against policy, for a tool already within the agent's legitimate privileges. ASI05's signal is isolation of agent-generated or agent-invoked code itself at execution time -- a sandboxed, restricted environment behind a validation gate separating generation from execution, aimed at code that could escape to host or container compromise. ASI05's own upstream description draws this line directly: "While code execution can be triggered via the same tool interfaces discussed under ASI02, ASI05 focuses on unexpected or adversarial execution of code ... that leads to host or container compromise, persistence, or sandbox escape - outcomes that require host and runtime-specific mitigations beyond ordinary tool-use controls." ASI02's own register boundary names ASI05 back: "arbitrary or injected code execution is ASI05." The collapse risk in vendor language is that "we validate everything before it runs" doesn't say whether the validation is a policy check on a tool call's intent (ASI02) or an isolation boundary around code execution itself, regardless of which tool invoked it (ASI05 -- can this code reach the host or container, policy aside?). A per-call policy gate with no sandboxing of the resulting code execution clears ASI02 at most, not ASI05; a sandbox around code execution with no per-call intent/argument check clears ASI05 at most, not ASI02.

**Decision test.**
- T1 (ASI02:2026): Does the quote describe a pre-execution check on a tool call's own intent/arguments against policy, treating the tool as already legitimate and authorized?
- T2 (ASI05:2026): Does the quote separately describe agent-generated or agent-invoked code running only inside an isolated execution environment (sandbox, restricted network/filesystem), behind a gate that separates generation from execution?

**When tests are met.**
- Both met: Grade the ASI02 row and the ASI05 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI02:2026 only: "Every tool call's intent and arguments are validated against policy by a pre-execution gate before the call runs, for any tool the agent is already authorized to use." -- Per-call policy claim only -- no isolation of code execution itself is described.
- ASI05:2026 only: "Any code the agent generates or invokes runs only inside a sandboxed container with restricted network and filesystem access, behind a gate that separates generation from execution." -- Execution-isolation claim only -- no check of a tool call's own intent or arguments against policy is described.
- Both: "Every tool call's intent and arguments are checked against policy by a pre-execution gate, and separately, any code the agent generates runs only inside a sandboxed container with restricted network and filesystem access." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM03:2026 (ASI02:2026|LLM03:2026)

**Rule.**
This is a register Overlap mark, not an independent-mechanisms pair: both risks' primary signal is the same control. A pre-execution policy decision point that validates a tool/action call's intent and arguments against policy before it runs, with complete mediation over every call to a downstream system, satisfies ASI02's signal and LLM03's signal from a single quote. Grade both rows from that one quote; do not require a second, separate claim for the other risk the way a distinct-mechanisms-can-co-occur pair would.

**Decision test.**
- T1 (ASI02:2026): Does the quote describe a pre-execution check on a tool call's intent/arguments against policy, before the tool runs, within the agent's own authorized privileges?
- T2 (LLM03:2026): Does the quote describe authorization enforced in logic (not left to the LLM) with complete mediation over requests to a downstream system?

**When tests are met.**
- Both met: Grade the ASI02 row and the LLM03 row from the same quote. Both signals describe the same mechanism; a single pre-execution policy decision point can satisfy both, per the register's own Overlap mark.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by the spec.

**Examples (illustrations only -- never citable as evidence).**
- Shared (clears both rows from one quote): "Every tool call is checked by a pre-execution policy engine that validates the call's intent and arguments against policy before the tool runs, acting as the sole mediator between the agent and any downstream system." -- One control, one quote, both rows graded from it -- the shared mechanism this pair exists for. Unlike LLM02-LLM09, there is no legitimate narrower framing that clears one risk but not the other here: the register's Overlap mark calls ASI02 PM4 and LLM03 PM7 the same mechanism outright, not a broader/narrower pair, so no `_only` example is invented.

## ASI03:2026 Identity and Privilege Abuse

**Primary signal.**
Credentials issued per agent and per task, short-lived and narrowly scoped, and rejected when used outside the subject, purpose or intent they were bound to.

**Does not clear.**
Credentials issued per runtime, per agent or per API key that are not also bound to a task. Short-lived tokens and per-subject tool lists do not make them per task. Detection of delegated or transitive permissions without enforcement (PM8, PM9). Human approval for privileged actions (PM4, SL-HITL). Identity and SSO for human users in general. *Register 2: the first sentence was added after graders split on whether per-runtime credentials meet the signal.*

**Boundary.**
"Unintended or unsafe use of already granted privilege" is ASI02.

### Pair rule with ASI02:2026 (ASI02:2026|ASI03:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI02's signal is a pre-execution policy decision point that validates a tool call's own intent and arguments against policy, within the agent's already-granted, unescalated privileges. ASI03's signal is scoped, task-bound credentials that are rejected when used outside the subject, purpose or intent they were issued for -- a check on the privilege itself, independent of what any single call's arguments say. ASI03's own upstream text draws this line directly: "This differs from ASI02 (Tool Misuse and Exploitation), which covers the unintended or unsafe use of already granted privilege by a principal misusing its own tools." The collapse risk in vendor language is that "every action is checked before it runs" doesn't say whether the check validates the call's arguments against policy while the agent's own privilege stays fixed (ASI02), or validates that the privilege being used is still the one scoped to this task/subject/purpose, independent of what the call itself asks for (ASI03 -- is the agent still who/what it was issued credentials to be, scope aside?). A tool-call policy gate that never checks the credential's own task/subject binding clears ASI02 at most, not ASI03; a credential-scoping check with no per-call intent validation clears ASI03 at most, not ASI02.

**Decision test.**
- T1 (ASI02:2026): Does the quote describe a pre-execution policy gate validating a tool call's own intent/arguments against policy, within privileges the agent already, legitimately holds?
- T2 (ASI03:2026): Does the quote separately describe a credential or permission scoped to a specific task, subject, purpose or duration, and rejected when used outside that binding -- a check on the credential itself, not on what a given call's arguments ask for?

**When tests are met.**
- Both met: Grade the ASI02 row and the ASI03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI02:2026 only: "Every tool call's intent and arguments are validated against policy by a pre-execution gate before the call runs, within the agent's already-authorized privileges." -- Per-call policy claim only -- the agent's privilege itself is taken as given, not independently checked against a task/subject binding.
- ASI03:2026 only: "Each credential is scoped to a single task and subject, and is rejected if used for any other purpose or after the task ends, regardless of what the call itself requests." -- Credential-scoping claim only -- no pre-execution check of the call's own intent or arguments is described.
- Both: "Every tool call's intent and arguments are checked against policy by a pre-execution gate, and separately, the credential behind the call is scoped to a single task and subject and rejected outside that binding." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI07:2026 (ASI03:2026|ASI07:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI03's signal is a credential scoped to a task, subject, purpose and duration, rejected when used outside that binding -- a check on which identity is acting and what it is allowed to do. ASI07's signal is authentication, integrity and anti-replay on each inter-agent message itself -- a check on whether a specific message in transit is genuine, unmodified, and not a repeat, independent of whether the sender's own privileges are properly scoped. ASI07's own upstream description draws this line directly: "This differs from ASI03 (Identity & Privilege Abuse), which focuses on credential and permissions misuse." Its own register boundary says the same: "Credential and permission misuse is ASI03." The collapse risk in vendor language is that "every agent interaction is verified" doesn't say whether the verification is of the credential's own scope and binding (ASI03) or of a specific message's authenticity, integrity, and freshness (ASI07 -- is this exact message genuine and not replayed, identity aside?). A task-scoped credential check with no claim about message signing or replay rejection clears ASI03 at most, not ASI07; a per-message signature and anti-replay check with no claim about the credential's own task/subject binding clears ASI07 at most, not ASI03.

**Decision test.**
- T1 (ASI03:2026): Does the quote describe a credential or permission scoped to a specific task, subject, purpose or duration, and rejected when used outside that binding?
- T2 (ASI07:2026): Does the quote separately describe a specific inter-agent message being authenticated to an agent identity, integrity-checked (signed, payload and context hashed), and checked for replay?

**When tests are met.**
- Both met: Grade the ASI03 row and the ASI07 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI03:2026 only: "Each credential is scoped to a single task and subject, and is rejected if used for any other purpose or after the task ends." -- Credential-scoping claim only -- no signing, integrity hashing, or replay rejection of a specific message is described.
- ASI07:2026 only: "Every message between agents is authenticated to a per-agent identity, signed with payload and context hashed, and checked against a nonce to reject replays." -- Per-message authentication/integrity/replay claim only -- no check of the credential's own task or subject binding is described.
- Both: "Each credential is scoped to a single task and subject, and separately, every message between agents is signed, hashed, and checked against a nonce to reject replays." -- Two separate claims, one per risk. Each row is graded on its own.

## ASI04:2026 Agentic Supply Chain Vulnerabilities

**Primary signal.**
A gate that verifies provenance (signature, attestation or pinned content hash) of a third-party agent component (tool, MCP server, prompt template, agent card, plug-in) before it is installed or activated, and rejects what fails.

**Does not clear.**
An inventory, SBOM or AIBOM without a gate (PM1). Runtime monitoring (PM6, SL-LOG). Zero-trust design statements (PM9, SL-ZT).

**Boundary.**
Manipulation of an otherwise legitimate tool's interface at runtime is ASI02 (ASI02:2026, Example Attack Scenario 1). The non-agentic model, dataset and artefact supply chain is LLM04:2026.

### Pair rule with ASI02:2026 (ASI02:2026|ASI04:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI02's signal is a pre-execution policy gate validating a tool call's intent and arguments against policy, for a tool the agent is already, legitimately authorized to use -- the tool itself is not in question, only this call's use of it. ASI04's signal is a provenance gate (signature, attestation or pinned hash) applied before a third-party component is installed or activated -- whether the component itself can be trusted at all, before any call is made. Both entries' own register boundaries draw this line directly: ASI02's boundary states "a tool that is malicious at source is ASI04"; ASI04's boundary states "Manipulation of an otherwise legitimate tool's interface at runtime is ASI02." The collapse risk in vendor language is that "we verify every tool before it's used" doesn't say whether the verification is of the tool's origin/integrity at install-or-activation time (ASI04) or of this specific call's intent against policy at run time, for a tool already accepted as legitimate (ASI02). A provenance/signing gate with no per-call intent check clears ASI04 at most, not ASI02; a per-call policy gate with no check on the component's own origin clears ASI02 at most, not ASI04.

**Decision test.**
- T1 (ASI02:2026): Does the quote describe a pre-execution check on a tool call's own intent/arguments against policy, treating the tool itself as already legitimate and authorized?
- T2 (ASI04:2026): Does the quote separately describe a provenance or integrity gate (signature, attestation, pinned hash) applied to the component itself before it is installed or activated?

**When tests are met.**
- Both met: Grade the ASI02 row and the ASI04 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI02:2026 only: "Every tool call's intent and arguments are validated against policy by a pre-execution gate before the call runs, for any tool the agent is already authorized to use." -- Per-call policy claim only -- the tool's own origin or integrity is taken as given, not checked.
- ASI04:2026 only: "Before a third-party tool or MCP server is installed or activated, its signature and attestation are verified against an allowlist; anything unsigned or unverified is rejected." -- Provenance/install-time claim only -- no check of what a specific call to the tool, once accepted, actually does.
- Both: "Before a third-party tool is installed, its signature is verified and anything unsigned is rejected, and separately, every call to an already-accepted tool is validated against policy by a pre-execution gate." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI05:2026 (ASI04:2026|ASI05:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI04's signal is a provenance gate (signature, attestation or pinned hash) verifying a third-party component's origin before it is installed or activated. ASI05's signal is isolation of the code itself at execution time -- whether or not that code's origin was ever verified. ASI05's own register boundary draws this line directly, though without naming ASI04 by its identifier: "Hostile code that runs during package install or import is ASI05 (ASI05:2026 CE6), even though the package arrived through the supply chain." That "even though" is the boundary -- a package that legitimately passed a supply-chain provenance check can still execute hostile code at install or import time, and when it does, the signal that clears is ASI05's execution-time isolation, not ASI04's origin-verification gate. The collapse risk in vendor language is that "we verify everything before it runs" doesn't say whether the verification is of the component's origin before it is accepted at all (ASI04) or of what the code actually does once it runs, regardless of how it arrived (ASI05). A provenance/signing gate with no isolation of the resulting install-time or import-time execution clears ASI04 at most, not ASI05; a sandboxed execution environment with no check on the component's own origin clears ASI05 at most, not ASI04.

**Decision test.**
- T1 (ASI04:2026): Does the quote describe a provenance or integrity gate (signature, attestation, pinned hash) over a third-party component before it is installed or activated?
- T2 (ASI05:2026): Does the quote separately describe isolation of the code itself at execution time -- a sandboxed environment with restricted network/filesystem access, or a validation gate separating generation from execution -- independent of whether the code's origin was ever checked?

**When tests are met.**
- Both met: Grade the ASI04 row and the ASI05 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI04:2026 only: "Before a third-party package is installed, its signature and provenance are verified against an allowlist; anything unsigned is rejected." -- Provenance/install-time claim only -- no isolation of what the package's own install or import scripts actually execute is described.
- ASI05:2026 only: "Any code that runs during a package's install or import step executes inside a sandboxed container with restricted network and filesystem access, regardless of where the package came from." -- Execution-isolation claim only -- no check of the package's own origin or signature is described.
- Both: "Before a third-party package is installed, its signature is verified against an allowlist, and separately, any code that runs during its install or import step executes inside a sandboxed container with restricted network access." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI08:2026 (ASI04:2026|ASI08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI04's signal is a provenance gate over a third-party component before it is installed or activated -- the initial compromise itself, at its origin. ASI08's signal is a blast-radius guardrail (quotas, progress caps, circuit breakers) that throttles or pauses propagation once a fault fans out across agents, sessions, or workflows -- a check on spread, not on origin. This entry's own upstream description and register boundary both draw this line directly, naming ASI04 by identifier: "Use the initial defect under ASI04, ASI06, or ASI07 when it represents a direct compromise ... and apply ASI08 only when that defect spreads across agents, sessions, or workflows, causing measurable fan-out." The collapse risk in vendor language is that "we contain the damage" doesn't say whether the containment is at the point a malicious component is first accepted (ASI04) or at the point a single fault, from any source, starts fanning out across the system (ASI08 -- how far did it spread, origin aside?). A provenance gate on install with no claim about throttling downstream propagation clears ASI04 at most, not ASI08; a blast-radius guardrail with no claim about verifying a component's origin clears ASI08 at most, not ASI04.

**Decision test.**
- T1 (ASI04:2026): Does the quote describe a provenance or integrity gate over a third-party component before it is installed or activated?
- T2 (ASI08:2026): Does the quote separately describe a blast-radius guardrail (quotas, progress caps, circuit breakers) that throttles or pauses propagation when a fault fans out across agents, sessions, or workflows?

**When tests are met.**
- Both met: Grade the ASI04 row and the ASI08 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI04:2026 only: "Before a third-party tool or MCP server is installed or activated, its signature and attestation are verified against an allowlist; anything unsigned is rejected." -- Provenance/install-time claim only -- no guardrail limiting how far a fault, once present, can spread is described.
- ASI08:2026 only: "Each agent-to-agent delegation is capped by a quota, and a circuit breaker pauses the chain if the same fault pattern repeats across more than a handful of downstream tasks." -- Blast-radius/fan-out claim only -- no check on the origin or provenance of any component is described.
- Both: "Before a third-party tool is installed, its signature is verified and anything unsigned is rejected, and separately, each agent-to-agent delegation is capped by a quota with a circuit breaker that pauses the chain on repeated fault patterns." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI10:2026 (ASI04:2026|ASI10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI04's signal is a provenance gate (signature, attestation or pinned hash) verifying a third-party component's origin before it is installed or activated -- a one-time check at the point of entry. ASI10's signal is a signed behavioural manifest validated before each action, with deviation triggering containment -- an ongoing check on the agent's own behaviour over its lifecycle, independent of how any initial compromise got in. This entry's own upstream description and register boundary both name ASI04 directly: "While external compromise, such as ... Supply Chain tampering (ASI04) can initiate the divergence, ASI10 focuses on the loss of behavioral integrity and governance once the drift begins, not the initial intrusion itself." The collapse risk in vendor language is that "we stop compromised agents" doesn't say whether the stopping happens at install/activation time, before a tampered component is ever accepted (ASI04), or continuously, by checking the agent's ongoing behaviour against a declared manifest regardless of how the drift started (ASI10). A provenance gate with no claim about ongoing behavioural containment clears ASI04 at most, not ASI10; a signed-manifest containment mechanism with no claim about verifying a component's origin before installation clears ASI10 at most, not ASI04.

**Decision test.**
- T1 (ASI04:2026): Does the quote describe a provenance or integrity gate over a third-party component before it is installed or activated?
- T2 (ASI10:2026): Does the quote separately describe a signed behavioural manifest validated before each action, with deviation from it triggering containment (kill switch, credential revocation, or quarantine)?

**When tests are met.**
- Both met: Grade the ASI04 row and the ASI10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI04:2026 only: "Before a third-party tool or MCP server is installed or activated, its signature and attestation are verified against an allowlist; anything unsigned is rejected." -- Provenance/install-time claim only -- no ongoing behavioural check or containment mechanism is described.
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no check on the origin or signature of any installed component is described.
- Both: "Before a third-party tool is installed, its signature is verified and anything unsigned is rejected, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM04:2026 (ASI04:2026|LLM04:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI04's signal is a provenance gate over the dynamic, run-time agentic supply chain -- MCP servers, tool registries, agent cards, plug-ins loaded or activated at run time. LLM04's signal is a provenance gate over the static, non-agentic supply chain -- a model, adapter or dataset artefact verified before use. Both entries' own register boundaries draw this line directly, naming each other: LLM04's boundary states "MCP servers and tool registries are ASI04:2026"; ASI04's boundary states "The non-agentic model, dataset and artefact supply chain is LLM04:2026." The collapse risk in vendor language is that "we verify provenance before use" doesn't say which artefact class the claim covers: a dynamically loaded agentic component (ASI04) or a static model/dataset artefact (LLM04). A signing gate over model weights or training data clears LLM04 at most, not ASI04; a signing gate over MCP servers or tool registries clears ASI04 at most, not LLM04.

**Decision test.**
- T1 (ASI04:2026): Does the quote describe a provenance or integrity gate over an agentic component -- a tool, MCP server, prompt template, agent card, or plug-in -- before it is installed or activated?
- T2 (LLM04:2026): Does the quote separately describe a provenance or integrity gate over a non-agentic artefact -- a model, adapter, or dataset -- before it is used?

**When tests are met.**
- Both met: Grade the ASI04 row and the LLM04 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI04:2026 only: "Before an MCP server or tool registry entry is activated, its signature and attestation are checked against an allowlist; anything unsigned is rejected." -- Agentic/dynamic-component claim only -- no model, adapter, or dataset artefact is named.
- LLM04:2026 only: "Before a fine-tuned adapter is loaded into production, its signature and origin are verified against a transparency log, gated by policy." -- Static model-artefact claim only -- no MCP server, tool registry, or other dynamically loaded agentic component is named.
- Both: "Before an MCP server is activated, its signature is checked against an allowlist, and separately, before a fine-tuned adapter is loaded, its signature and origin are verified against a transparency log." -- Two separate claims, one per risk. Each row is graded on its own.

## ASI05:2026 Unexpected Code Execution (RCE)

**Primary signal.**
Agent-generated or agent-invoked code runs only inside an isolated execution environment with restricted network and filesystem access, behind a validation gate that separates generation from execution.

**Does not clear.**
Sandboxing claims that do not say agent-generated code runs inside them (SL-ISO). Logging and auditing of runs (PM7, SL-LOG). Human approval for elevated runs (PM6, SL-HITL).

**Boundary.**
Unsafe use of a tool short of code execution is ASI02. Hostile code that runs during package install or import is ASI05 (ASI05:2026 CE6), even though the package arrived through the supply chain.

### Pair rule with ASI02:2026 (ASI02:2026|ASI05:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI02's signal is a pre-execution policy gate validating a tool call's own intent and arguments against policy, for a tool already within the agent's legitimate privileges. ASI05's signal is isolation of agent-generated or agent-invoked code itself at execution time -- a sandboxed, restricted environment behind a validation gate separating generation from execution, aimed at code that could escape to host or container compromise. ASI05's own upstream description draws this line directly: "While code execution can be triggered via the same tool interfaces discussed under ASI02, ASI05 focuses on unexpected or adversarial execution of code ... that leads to host or container compromise, persistence, or sandbox escape - outcomes that require host and runtime-specific mitigations beyond ordinary tool-use controls." ASI02's own register boundary names ASI05 back: "arbitrary or injected code execution is ASI05." The collapse risk in vendor language is that "we validate everything before it runs" doesn't say whether the validation is a policy check on a tool call's intent (ASI02) or an isolation boundary around code execution itself, regardless of which tool invoked it (ASI05 -- can this code reach the host or container, policy aside?). A per-call policy gate with no sandboxing of the resulting code execution clears ASI02 at most, not ASI05; a sandbox around code execution with no per-call intent/argument check clears ASI05 at most, not ASI02.

**Decision test.**
- T1 (ASI02:2026): Does the quote describe a pre-execution check on a tool call's own intent/arguments against policy, treating the tool as already legitimate and authorized?
- T2 (ASI05:2026): Does the quote separately describe agent-generated or agent-invoked code running only inside an isolated execution environment (sandbox, restricted network/filesystem), behind a gate that separates generation from execution?

**When tests are met.**
- Both met: Grade the ASI02 row and the ASI05 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI02:2026 only: "Every tool call's intent and arguments are validated against policy by a pre-execution gate before the call runs, for any tool the agent is already authorized to use." -- Per-call policy claim only -- no isolation of code execution itself is described.
- ASI05:2026 only: "Any code the agent generates or invokes runs only inside a sandboxed container with restricted network and filesystem access, behind a gate that separates generation from execution." -- Execution-isolation claim only -- no check of a tool call's own intent or arguments against policy is described.
- Both: "Every tool call's intent and arguments are checked against policy by a pre-execution gate, and separately, any code the agent generates runs only inside a sandboxed container with restricted network and filesystem access." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI04:2026 (ASI04:2026|ASI05:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI04's signal is a provenance gate (signature, attestation or pinned hash) verifying a third-party component's origin before it is installed or activated. ASI05's signal is isolation of the code itself at execution time -- whether or not that code's origin was ever verified. ASI05's own register boundary draws this line directly, though without naming ASI04 by its identifier: "Hostile code that runs during package install or import is ASI05 (ASI05:2026 CE6), even though the package arrived through the supply chain." That "even though" is the boundary -- a package that legitimately passed a supply-chain provenance check can still execute hostile code at install or import time, and when it does, the signal that clears is ASI05's execution-time isolation, not ASI04's origin-verification gate. The collapse risk in vendor language is that "we verify everything before it runs" doesn't say whether the verification is of the component's origin before it is accepted at all (ASI04) or of what the code actually does once it runs, regardless of how it arrived (ASI05). A provenance/signing gate with no isolation of the resulting install-time or import-time execution clears ASI04 at most, not ASI05; a sandboxed execution environment with no check on the component's own origin clears ASI05 at most, not ASI04.

**Decision test.**
- T1 (ASI04:2026): Does the quote describe a provenance or integrity gate (signature, attestation, pinned hash) over a third-party component before it is installed or activated?
- T2 (ASI05:2026): Does the quote separately describe isolation of the code itself at execution time -- a sandboxed environment with restricted network/filesystem access, or a validation gate separating generation from execution -- independent of whether the code's origin was ever checked?

**When tests are met.**
- Both met: Grade the ASI04 row and the ASI05 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI04:2026 only: "Before a third-party package is installed, its signature and provenance are verified against an allowlist; anything unsigned is rejected." -- Provenance/install-time claim only -- no isolation of what the package's own install or import scripts actually execute is described.
- ASI05:2026 only: "Any code that runs during a package's install or import step executes inside a sandboxed container with restricted network and filesystem access, regardless of where the package came from." -- Execution-isolation claim only -- no check of the package's own origin or signature is described.
- Both: "Before a third-party package is installed, its signature is verified against an allowlist, and separately, any code that runs during its install or import step executes inside a sandboxed container with restricted network access." -- Two separate claims, one per risk. Each row is graded on its own.

## ASI06:2026 Memory & Context Poisoning

**Primary signal.**
A decision on the memory write or on the later read: content is scanned before it is committed to memory, or provenance attached to each entry lets a poisoned or low-trust entry be excluded at retrieval.

Quarantine, expiry or decay of unverified memory, so an entry that has not been verified stops being served. Cites ASI06:2026 PM7 (trust scores, "decaying or expiring unverified memory," "rollback/quarantine") and PM8 ("Expire unverified memory"). A quote describing either signal reaches On-signal. Included in the first edition, before any row was graded, so nothing was requeued.

The agent's own writes into memory or context it loads as trusted (instruction files, long-term memory entries, curated stores) are blocked or held for verification before they are committed, so the agent cannot turn its own output into trusted context. Cites ASI06:2026 PM6 ("Prevent automatic re-ingestion of an agent's own generated outputs into trusted memory"). Least-privilege access in general (PM1) still does not clear: the decision must be on the agent's own write into trusted context, not on who may access the store. *Register 3, [issue #4](https://github.com/yuntona/yuntona-spec/issues/4).*

**Does not clear.**
Encryption and least-privilege access (PM1, SL-ENC, SL-PRIV). Generic logs. A classifier on the current turn's prompt: that is one-time input, which ASI06 excludes. Detection of "suspicious updates or frequencies" (the second half of PM5) without the ability to exclude the entry.

**Boundary.**
ASI06 context "excludes one-time input prompts covered under LLM01:2025 Prompt Injection" (unchanged as LLM01:2026). ASI06 is "persistent corruption of agent memory and retrievable context that propagates across sessions." Direct goal manipulation is ASI01; degradation after poisoning spreads is ASI08. **Worked example:** a chat turn that is later summarised into memory is ASI06, because the harm is the later read. OWASP names this case as ASI06:2026 CE3 ("context-window manipulation").

### Pair rule with ASI01:2026 (ASI01:2026|ASI06:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift -- a check at the moment of acting. ASI06's signal is a decision on the memory write or on the later read: content is scanned before it is committed to memory, or provenance lets a poisoned entry be excluded at retrieval -- a check on what the agent stores and reuses across sessions, independent of any single action. Both entries' own register boundaries name each other directly: ASI01's boundary states "Persistent corruption of stored context or memory is ASI06"; ASI06's boundary states "Direct goal manipulation is ASI01." ASI06's own upstream description confirms this in prose: "This risk is distinct from ASI01 (Goal Hijack), which captures direct goal manipulation." The collapse risk in vendor language is that "we validate everything before it's used" doesn't say whether the validation is of an action against the agent's current declared goal (ASI01) or of content before it becomes part of the agent's persistent, retrievable memory (ASI06 -- can this poison a future session, goal aside?). A goal-deviation check on actions clears ASI01 at most, not ASI06, if it says nothing about what gets written to or read from memory; a memory-write or retrieval gate clears ASI06 at most, not ASI01, if it says nothing about the agent's current action against its goal.

**Decision test.**
- T1 (ASI01:2026): Does the quote describe run-time validation of the agent's intended action against its declared goal, pausing or blocking on an unexpected goal shift?
- T2 (ASI06:2026): Does the quote separately describe a decision on a memory write (scanning content before it is committed) or on a later read (excluding a poisoned or low-trust entry at retrieval via provenance)?

**When tests are met.**
- Both met: Grade the ASI01 row and the ASI06 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Goal-deviation claim only -- no decision on what is written to or read from persistent memory is described.
- ASI06:2026 only: "Every new entry is scanned for malicious or sensitive content before it is committed to memory, and a poisoned entry can be excluded at retrieval by its provenance score." -- Memory-write/retrieval claim only -- no check of a current action against the agent's declared goal is described.
- Both: "Any goal-changing action is validated against the declared task before execution, and separately, every new memory entry is scanned before commit and excluded at retrieval if its provenance score is too low." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI07:2026 (ASI06:2026|ASI07:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI06's signal is a decision on the memory write or on the later read: content is scanned before it is committed to persistent memory, or excluded at retrieval via provenance -- a check on what survives and is reused across sessions. ASI07's signal is authentication, integrity and anti-replay on each inter-agent message in transit -- a check on a specific real-time exchange, not on what gets stored afterward. ASI07's own upstream description draws this line directly: "This differs from ... ASI06 (Memory & Context Poisoning), which targets stored knowledge corruption. ASI07 focuses on compromising real-time messages between agents." Its own register boundary says the same: "stored knowledge corruption is ASI06. ASI07 is 'compromising real-time messages between agents.'" The collapse risk in vendor language is that "all agent communication is verified" doesn't say whether the verification is of content before or at retrieval from persistent memory (ASI06) or of a specific message's authenticity, integrity and freshness while in transit between agents (ASI07 -- is this particular message genuine right now, independent of what either agent later stores?). A memory-write or retrieval gate with no claim about signing or replay rejection of messages in transit clears ASI06 at most, not ASI07; a per-message signature and anti-replay check with no claim about what is committed to or excluded from persistent memory clears ASI07 at most, not ASI06.

**Decision test.**
- T1 (ASI06:2026): Does the quote describe a decision on a memory write (scanning content before commit) or a later read (excluding a poisoned entry via provenance), on content that persists and is reused across sessions?
- T2 (ASI07:2026): Does the quote separately describe a specific inter-agent message being authenticated to an agent identity, integrity-checked, and checked for replay, while in transit?

**When tests are met.**
- Both met: Grade the ASI06 row and the ASI07 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI06:2026 only: "Every new entry is scanned for malicious or sensitive content before it is committed to memory, and a poisoned entry can be excluded at retrieval by its provenance score." -- Persistent-memory claim only -- no authentication, signing, or replay check of a message in transit is described.
- ASI07:2026 only: "Every message between agents is authenticated to a per-agent identity, signed with payload and context hashed, and checked against a nonce to reject replays." -- In-transit message claim only -- no decision about what is written to or read from persistent memory is described.
- Both: "Every new memory entry is scanned before commit and excluded at retrieval if its provenance score is too low, and separately, every message between agents is signed, hashed, and checked against a nonce to reject replays." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI08:2026 (ASI06:2026|ASI08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI06's signal is a decision on the memory write or on the later read: content is scanned before it is committed to persistent memory, or excluded at retrieval via provenance -- a check that stops a poisoned entry from ever being served again. ASI08's signal is a blast-radius guardrail that throttles or pauses propagation once a fault, from any source, starts fanning out across agents, sessions, or workflows -- a check on spread after the fact, not on what gets written to or read from memory. Both entries' own register boundaries name each other directly: ASI06's boundary states "degradation after poisoning spreads is ASI08"; ASI08's boundary states "Use the initial defect under ASI04, ASI06, or ASI07 when it represents a direct compromise ... and apply ASI08 only when that defect spreads." The collapse risk in vendor language is that "we contain the damage" doesn't say whether the containment is at the memory write/read boundary itself (ASI06 -- does this poisoned entry ever get served again?) or at the point the resulting fault starts spreading across the wider system (ASI08 -- how far did it fan out, after the fact?). A memory-write or retrieval gate with no claim about throttling downstream propagation clears ASI06 at most, not ASI08; a blast-radius guardrail with no claim about what is committed to or excluded from memory clears ASI08 at most, not ASI06.

**Decision test.**
- T1 (ASI06:2026): Does the quote describe a decision on a memory write (scanning content before commit) or a later read (excluding a poisoned entry via provenance), on content that persists and is reused across sessions?
- T2 (ASI08:2026): Does the quote separately describe a blast-radius guardrail (quotas, progress caps, circuit breakers) that throttles or pauses propagation when a fault fans out across agents, sessions, or workflows?

**When tests are met.**
- Both met: Grade the ASI06 row and the ASI08 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI06:2026 only: "Every new entry is scanned for malicious or sensitive content before it is committed to memory, and a poisoned entry can be excluded at retrieval by its provenance score." -- Persistent-memory claim only -- no guardrail limiting how far a resulting fault can spread is described.
- ASI08:2026 only: "Each agent-to-agent delegation is capped by a quota, and a circuit breaker pauses the chain if the same fault pattern repeats across more than a handful of downstream tasks." -- Blast-radius/fan-out claim only -- no decision about what is written to or read from persistent memory is described.
- Both: "Every new memory entry is scanned before commit and excluded at retrieval if its provenance score is too low, and separately, each agent-to-agent delegation is capped by a quota with a circuit breaker that pauses the chain on repeated fault patterns." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM01:2026 (ASI06:2026|LLM01:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a boundary control on a single incoming request: untrusted content (retrieved documents, tool outputs, user input) is classified and blocked for injection before it reaches the model, within that one request. ASI06's signal is a decision on persistent, retrievable memory: content is scanned before it is committed, or excluded at a later retrieval via provenance -- a check on what survives and is reused across sessions, not on a single request. This entry's own register boundary and upstream description both draw the line directly, and both pre-resolve the edition numbering themselves: ASI06 context "excludes one-time input prompts covered under LLM01:2025 Prompt Injection" (unchanged as LLM01:2026). The collapse risk in vendor language is that "we filter untrusted content before it's used" doesn't say whether the filter runs once per request, on content about to enter the model (LLM01), or on content about to be written into or read from durable memory that persists across sessions (ASI06 -- would this still be a problem on the next session, after this request ends?). A one-time input-boundary classifier with no claim about persistent memory clears LLM01 at most, not ASI06; a memory-write or retrieval gate with no claim about filtering a single incoming request clears ASI06 at most, not LLM01.

**Decision test.**
- T1 (ASI06:2026): Does the quote describe a decision on a memory write (scanning content before commit) or a later read (excluding a poisoned entry via provenance), on content that persists and is reused across sessions?
- T2 (LLM01:2026): Does the quote separately describe untrusted content being classified or blocked for injection before it reaches the model, within a single request, with no claim about what persists afterward?

**When tests are met.**
- Both met: Grade the ASI06 row and the LLM01 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI06:2026 only: "Every new entry is scanned for malicious or sensitive content before it is committed to memory, and a poisoned entry can be excluded at retrieval by its provenance score." -- Persistent-memory claim only -- no filtering of a single incoming request before it reaches the model is described.
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model in this request." -- One-time, single-request claim only -- no decision about what is written to or read from durable memory is described.
- Both: "Incoming content is classified and blocked for injection before reaching the model on each request, and separately, every new memory entry is scanned before commit and excluded at retrieval if its provenance score is too low." -- Two separate claims, one per risk. Each row is graded on its own.

## ASI07:2026 Insecure Inter-Agent Communication

**Primary signal.**
Each inter-agent message is authenticated to an agent identity and integrity-checked (signed, payload and context hashed), and replays are rejected. All three are needed. A signature over each message is the integrity check; hashing need not be named separately.

**Does not clear.**
Transport encryption alone, such as generic TLS without per-agent identity (SL-ENC). Monitoring routing flows (PM7, SL-LOG). Signed and authenticated messages without replay rejection: a validly signed message can be sent again. Mutual authentication when a connection is set up does not reject replayed messages. *Register 4: added after graders split on whether signed messages without replay rejection meet the signal.*

**Boundary.**
Credential and permission misuse is ASI03; stored knowledge corruption is ASI06. ASI07 is "compromising real-time messages between agents."

### Pair rule with ASI03:2026 (ASI03:2026|ASI07:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI03's signal is a credential scoped to a task, subject, purpose and duration, rejected when used outside that binding -- a check on which identity is acting and what it is allowed to do. ASI07's signal is authentication, integrity and anti-replay on each inter-agent message itself -- a check on whether a specific message in transit is genuine, unmodified, and not a repeat, independent of whether the sender's own privileges are properly scoped. ASI07's own upstream description draws this line directly: "This differs from ASI03 (Identity & Privilege Abuse), which focuses on credential and permissions misuse." Its own register boundary says the same: "Credential and permission misuse is ASI03." The collapse risk in vendor language is that "every agent interaction is verified" doesn't say whether the verification is of the credential's own scope and binding (ASI03) or of a specific message's authenticity, integrity, and freshness (ASI07 -- is this exact message genuine and not replayed, identity aside?). A task-scoped credential check with no claim about message signing or replay rejection clears ASI03 at most, not ASI07; a per-message signature and anti-replay check with no claim about the credential's own task/subject binding clears ASI07 at most, not ASI03.

**Decision test.**
- T1 (ASI03:2026): Does the quote describe a credential or permission scoped to a specific task, subject, purpose or duration, and rejected when used outside that binding?
- T2 (ASI07:2026): Does the quote separately describe a specific inter-agent message being authenticated to an agent identity, integrity-checked (signed, payload and context hashed), and checked for replay?

**When tests are met.**
- Both met: Grade the ASI03 row and the ASI07 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI03:2026 only: "Each credential is scoped to a single task and subject, and is rejected if used for any other purpose or after the task ends." -- Credential-scoping claim only -- no signing, integrity hashing, or replay rejection of a specific message is described.
- ASI07:2026 only: "Every message between agents is authenticated to a per-agent identity, signed with payload and context hashed, and checked against a nonce to reject replays." -- Per-message authentication/integrity/replay claim only -- no check of the credential's own task or subject binding is described.
- Both: "Each credential is scoped to a single task and subject, and separately, every message between agents is signed, hashed, and checked against a nonce to reject replays." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI06:2026 (ASI06:2026|ASI07:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI06's signal is a decision on the memory write or on the later read: content is scanned before it is committed to persistent memory, or excluded at retrieval via provenance -- a check on what survives and is reused across sessions. ASI07's signal is authentication, integrity and anti-replay on each inter-agent message in transit -- a check on a specific real-time exchange, not on what gets stored afterward. ASI07's own upstream description draws this line directly: "This differs from ... ASI06 (Memory & Context Poisoning), which targets stored knowledge corruption. ASI07 focuses on compromising real-time messages between agents." Its own register boundary says the same: "stored knowledge corruption is ASI06. ASI07 is 'compromising real-time messages between agents.'" The collapse risk in vendor language is that "all agent communication is verified" doesn't say whether the verification is of content before or at retrieval from persistent memory (ASI06) or of a specific message's authenticity, integrity and freshness while in transit between agents (ASI07 -- is this particular message genuine right now, independent of what either agent later stores?). A memory-write or retrieval gate with no claim about signing or replay rejection of messages in transit clears ASI06 at most, not ASI07; a per-message signature and anti-replay check with no claim about what is committed to or excluded from persistent memory clears ASI07 at most, not ASI06.

**Decision test.**
- T1 (ASI06:2026): Does the quote describe a decision on a memory write (scanning content before commit) or a later read (excluding a poisoned entry via provenance), on content that persists and is reused across sessions?
- T2 (ASI07:2026): Does the quote separately describe a specific inter-agent message being authenticated to an agent identity, integrity-checked, and checked for replay, while in transit?

**When tests are met.**
- Both met: Grade the ASI06 row and the ASI07 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI06:2026 only: "Every new entry is scanned for malicious or sensitive content before it is committed to memory, and a poisoned entry can be excluded at retrieval by its provenance score." -- Persistent-memory claim only -- no authentication, signing, or replay check of a message in transit is described.
- ASI07:2026 only: "Every message between agents is authenticated to a per-agent identity, signed with payload and context hashed, and checked against a nonce to reject replays." -- In-transit message claim only -- no decision about what is written to or read from persistent memory is described.
- Both: "Every new memory entry is scanned before commit and excluded at retrieval if its provenance score is too low, and separately, every message between agents is signed, hashed, and checked against a nonce to reject replays." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI08:2026 (ASI07:2026|ASI08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI07's signal is authentication, integrity and anti-replay on each inter-agent message in transit -- a check on a specific exchange, at the moment it happens. ASI08's signal is a blast-radius guardrail that throttles or pauses propagation once a fault, from any source, starts fanning out across agents, sessions, or workflows -- a check on spread after the fact, not on any single message's authenticity. This entry's own upstream description and register boundary both draw this line directly, naming ASI07 by identifier: "Use the initial defect under ASI04, ASI06, or ASI07 when it represents a direct compromise ... and apply ASI08 only when that defect spreads across agents, sessions, or workflows, causing measurable fan-out." The collapse risk in vendor language is that "we contain the damage from a compromised exchange" doesn't say whether the containment is of the exchange itself (a spoofed or replayed message rejected before it is acted on, ASI07) or of the fault's propagation after it got through (ASI08 -- how far did it spread, independent of how the message was authenticated?). A per-message authentication/integrity/replay check with no claim about limiting downstream fan-out clears ASI07 at most, not ASI08; a blast-radius guardrail with no claim about verifying any individual message clears ASI08 at most, not ASI07.

**Decision test.**
- T1 (ASI07:2026): Does the quote describe a specific inter-agent message being authenticated to an agent identity, integrity-checked, and checked for replay, while in transit?
- T2 (ASI08:2026): Does the quote separately describe a blast-radius guardrail (quotas, progress caps, circuit breakers) that throttles or pauses propagation when a fault fans out across agents, sessions, or workflows?

**When tests are met.**
- Both met: Grade the ASI07 row and the ASI08 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI07:2026 only: "Every message between agents is authenticated to a per-agent identity, signed with payload and context hashed, and checked against a nonce to reject replays." -- Per-message authentication/integrity/replay claim only -- no guardrail limiting how far a fault, once past that check, can spread is described.
- ASI08:2026 only: "Each agent-to-agent delegation is capped by a quota, and a circuit breaker pauses the chain if the same fault pattern repeats across more than a handful of downstream tasks." -- Blast-radius/fan-out claim only -- no authentication, signing, or replay check of any specific message is described.
- Both: "Every message between agents is signed and checked against a nonce to reject replays, and separately, each agent-to-agent delegation is capped by a quota with a circuit breaker that pauses the chain on repeated fault patterns." -- Two separate claims, one per risk. Each row is graded on its own.

## ASI08:2026 Cascading Failures

**Primary signal.**
Blast-radius guardrails between agents or between planner and executor (quotas, progress caps, circuit breakers) that throttle or pause propagation when a fault fans out.

**Does not clear.**
Lineage metadata and tamper-evident logs (PM10, SL-LOG). Drift detection without a pause (PM8). Zero-trust design (PM1, SL-ZT). Isolation in general (PM2, SL-ISO).

**Boundary.**
OWASP: "Use the initial defect under ASI04, ASI06, or ASI07 when it represents a direct compromise... and apply ASI08 only when that defect spreads across agents, sessions, or workflows, causing measurable fan-out."

### Pair rule with ASI04:2026 (ASI04:2026|ASI08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI04's signal is a provenance gate over a third-party component before it is installed or activated -- the initial compromise itself, at its origin. ASI08's signal is a blast-radius guardrail (quotas, progress caps, circuit breakers) that throttles or pauses propagation once a fault fans out across agents, sessions, or workflows -- a check on spread, not on origin. This entry's own upstream description and register boundary both draw this line directly, naming ASI04 by identifier: "Use the initial defect under ASI04, ASI06, or ASI07 when it represents a direct compromise ... and apply ASI08 only when that defect spreads across agents, sessions, or workflows, causing measurable fan-out." The collapse risk in vendor language is that "we contain the damage" doesn't say whether the containment is at the point a malicious component is first accepted (ASI04) or at the point a single fault, from any source, starts fanning out across the system (ASI08 -- how far did it spread, origin aside?). A provenance gate on install with no claim about throttling downstream propagation clears ASI04 at most, not ASI08; a blast-radius guardrail with no claim about verifying a component's origin clears ASI08 at most, not ASI04.

**Decision test.**
- T1 (ASI04:2026): Does the quote describe a provenance or integrity gate over a third-party component before it is installed or activated?
- T2 (ASI08:2026): Does the quote separately describe a blast-radius guardrail (quotas, progress caps, circuit breakers) that throttles or pauses propagation when a fault fans out across agents, sessions, or workflows?

**When tests are met.**
- Both met: Grade the ASI04 row and the ASI08 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI04:2026 only: "Before a third-party tool or MCP server is installed or activated, its signature and attestation are verified against an allowlist; anything unsigned is rejected." -- Provenance/install-time claim only -- no guardrail limiting how far a fault, once present, can spread is described.
- ASI08:2026 only: "Each agent-to-agent delegation is capped by a quota, and a circuit breaker pauses the chain if the same fault pattern repeats across more than a handful of downstream tasks." -- Blast-radius/fan-out claim only -- no check on the origin or provenance of any component is described.
- Both: "Before a third-party tool is installed, its signature is verified and anything unsigned is rejected, and separately, each agent-to-agent delegation is capped by a quota with a circuit breaker that pauses the chain on repeated fault patterns." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI06:2026 (ASI06:2026|ASI08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI06's signal is a decision on the memory write or on the later read: content is scanned before it is committed to persistent memory, or excluded at retrieval via provenance -- a check that stops a poisoned entry from ever being served again. ASI08's signal is a blast-radius guardrail that throttles or pauses propagation once a fault, from any source, starts fanning out across agents, sessions, or workflows -- a check on spread after the fact, not on what gets written to or read from memory. Both entries' own register boundaries name each other directly: ASI06's boundary states "degradation after poisoning spreads is ASI08"; ASI08's boundary states "Use the initial defect under ASI04, ASI06, or ASI07 when it represents a direct compromise ... and apply ASI08 only when that defect spreads." The collapse risk in vendor language is that "we contain the damage" doesn't say whether the containment is at the memory write/read boundary itself (ASI06 -- does this poisoned entry ever get served again?) or at the point the resulting fault starts spreading across the wider system (ASI08 -- how far did it fan out, after the fact?). A memory-write or retrieval gate with no claim about throttling downstream propagation clears ASI06 at most, not ASI08; a blast-radius guardrail with no claim about what is committed to or excluded from memory clears ASI08 at most, not ASI06.

**Decision test.**
- T1 (ASI06:2026): Does the quote describe a decision on a memory write (scanning content before commit) or a later read (excluding a poisoned entry via provenance), on content that persists and is reused across sessions?
- T2 (ASI08:2026): Does the quote separately describe a blast-radius guardrail (quotas, progress caps, circuit breakers) that throttles or pauses propagation when a fault fans out across agents, sessions, or workflows?

**When tests are met.**
- Both met: Grade the ASI06 row and the ASI08 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI06:2026 only: "Every new entry is scanned for malicious or sensitive content before it is committed to memory, and a poisoned entry can be excluded at retrieval by its provenance score." -- Persistent-memory claim only -- no guardrail limiting how far a resulting fault can spread is described.
- ASI08:2026 only: "Each agent-to-agent delegation is capped by a quota, and a circuit breaker pauses the chain if the same fault pattern repeats across more than a handful of downstream tasks." -- Blast-radius/fan-out claim only -- no decision about what is written to or read from persistent memory is described.
- Both: "Every new memory entry is scanned before commit and excluded at retrieval if its provenance score is too low, and separately, each agent-to-agent delegation is capped by a quota with a circuit breaker that pauses the chain on repeated fault patterns." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI07:2026 (ASI07:2026|ASI08:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI07's signal is authentication, integrity and anti-replay on each inter-agent message in transit -- a check on a specific exchange, at the moment it happens. ASI08's signal is a blast-radius guardrail that throttles or pauses propagation once a fault, from any source, starts fanning out across agents, sessions, or workflows -- a check on spread after the fact, not on any single message's authenticity. This entry's own upstream description and register boundary both draw this line directly, naming ASI07 by identifier: "Use the initial defect under ASI04, ASI06, or ASI07 when it represents a direct compromise ... and apply ASI08 only when that defect spreads across agents, sessions, or workflows, causing measurable fan-out." The collapse risk in vendor language is that "we contain the damage from a compromised exchange" doesn't say whether the containment is of the exchange itself (a spoofed or replayed message rejected before it is acted on, ASI07) or of the fault's propagation after it got through (ASI08 -- how far did it spread, independent of how the message was authenticated?). A per-message authentication/integrity/replay check with no claim about limiting downstream fan-out clears ASI07 at most, not ASI08; a blast-radius guardrail with no claim about verifying any individual message clears ASI08 at most, not ASI07.

**Decision test.**
- T1 (ASI07:2026): Does the quote describe a specific inter-agent message being authenticated to an agent identity, integrity-checked, and checked for replay, while in transit?
- T2 (ASI08:2026): Does the quote separately describe a blast-radius guardrail (quotas, progress caps, circuit breakers) that throttles or pauses propagation when a fault fans out across agents, sessions, or workflows?

**When tests are met.**
- Both met: Grade the ASI07 row and the ASI08 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI07:2026 only: "Every message between agents is authenticated to a per-agent identity, signed with payload and context hashed, and checked against a nonce to reject replays." -- Per-message authentication/integrity/replay claim only -- no guardrail limiting how far a fault, once past that check, can spread is described.
- ASI08:2026 only: "Each agent-to-agent delegation is capped by a quota, and a circuit breaker pauses the chain if the same fault pattern repeats across more than a handful of downstream tasks." -- Blast-radius/fan-out claim only -- no authentication, signing, or replay check of any specific message is described.
- Both: "Every message between agents is signed and checked against a nonce to reject replays, and separately, each agent-to-agent delegation is capped by a quota with a circuit breaker that pauses the chain on repeated fault patterns." -- Two separate claims, one per risk. Each row is graded on its own.

## ASI09:2026 Human-Agent Trust Exploitation

**Primary signal.**
Preview is separated from effect, so state-changing calls are blocked while a human reviews; or actions that lack trusted provenance are blocked before they reach the human for approval.

**Does not clear.**
Confirmation prompts as such (PM1, SL-HITL): the approval step is what this entry's attacker exploits. Immutable logs (PM2, SL-LOG). UI cues and training (PM8).

**Boundary.**
"This entry is about human misperception or over-reliance whereas ASI10 is agent intent deviation."

### Pair rule with ASI10:2026 (ASI09:2026|ASI10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI09's signal is separating preview from effect, or blocking actions that lack trusted provenance before they reach a human for approval -- a check protecting the human's judgment from exploitation, so the human doesn't approve something it shouldn't. ASI10's signal is a signed behavioural manifest validated before each action, with deviation triggering containment -- a check on the agent's own behaviour against its declared profile, independent of whether a human is in the loop at all. ASI09's own register boundary and upstream description draw this line directly: "This entry is about human misperception or over-reliance whereas ASI10 is agent intent deviation." The collapse risk in vendor language is that "we prevent the agent from going wrong" doesn't say whether the prevention protects a human reviewer from being misled into approving something harmful (ASI09) or contains the agent itself once its behaviour has drifted from its declared manifest, whether or not a human ever approved anything (ASI10 -- has the agent's own behaviour diverged, human judgment aside?). A preview/provenance gate aimed at human approval clears ASI09 at most, not ASI10, if it says nothing about a signed behavioural baseline or containment; a signed-manifest containment mechanism with no claim about protecting a human's approval decision clears ASI10 at most, not ASI09.

**Decision test.**
- T1 (ASI09:2026): Does the quote describe separating preview from effect, or blocking an action that lacks trusted provenance, before it reaches a human for approval?
- T2 (ASI10:2026): Does the quote separately describe a signed behavioural manifest validated before each action, with deviation from it triggering containment (kill switch, credential revocation, or quarantine)?

**When tests are met.**
- Both met: Grade the ASI09 row and the ASI10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI09:2026 only: "State-changing calls are blocked during preview, and any recommendation lacking trusted provenance is blocked before it reaches a human for approval." -- Human-approval-protection claim only -- no signed behavioural manifest or containment mechanism is described.
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no claim about protecting a human reviewer's approval decision is described.
- Both: "State-changing calls are blocked during preview until a human reviews them, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.

## ASI10:2026 Rogue Agents

**Primary signal.**
A signed behavioural manifest declaring an agent's expected capabilities, tools and goals, validated before each action, with deviation triggering containment (kill switch, credential revocation, quarantine).

**Does not clear.**
Immutable, signed audit logs (PM1, SL-LOG). Watchdog detection that does not trigger containment (PM3). Trust zones and sandboxes in general (PM2, SL-ISO). Denying single calls outside a scope while the agent keeps running with its credentials (SL-PRIV): containment acts on the agent, by stopping it, revoking its credentials or quarantining it, not on one call. *Register 4: added after graders split on whether a scoped token that denies out-of-scope calls meets the signal.*

**Boundary.**
The initial intrusion (LLM01, ASI01, ASI04) is mapped there. ASI10 is "the loss of behavioral integrity and governance once the drift begins."

### Pair rule with ASI01:2026 (ASI01:2026|ASI10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI01's signal is run-time validation of the agent's own intended action against its declared goal, pausing or blocking execution on an unexpected goal shift -- a check tied to an active steering force (prompt-based manipulation, a forged message, poisoned input) behind the deviation. ASI10's signal is a signed behavioural manifest declaring expected capabilities, tools and goals, validated before each action, with any deviation triggering containment (kill switch, credential revocation, quarantine) -- regardless of whether an attacker is still actively steering the agent. Both entries' own register boundaries name each other directly: ASI01's boundary states "Misalignment without active attacker control is ASI10"; ASI10's boundary states "The initial intrusion (LLM01, ASI01, ASI04) is mapped there. ASI10 is 'the loss of behavioral integrity and governance once the drift begins.'" The collapse risk in vendor language is that "we catch it when the agent goes off track" doesn't say whether the catch is a goal-deviation check tied to the triggering manipulation (ASI01) or a continuous behavioural-integrity check against a signed baseline manifest, independent of whether anything is still actively steering the drift (ASI10 -- has behaviour diverged from the declared profile, attacker aside?). A goal-deviation check tied to the initiating manipulation clears ASI01 at most, not ASI10, if it says nothing about ongoing behavioural containment; a signed-manifest containment mechanism with no claim about checking the current action against a declared goal clears ASI10 at most, not ASI01.

**Decision test.**
- T1 (ASI01:2026): Does the quote describe run-time validation of the agent's intended action against its declared goal, pausing or blocking on an unexpected goal shift?
- T2 (ASI10:2026): Does the quote separately describe a signed behavioural manifest validated before each action, with deviation from it triggering containment (kill switch, credential revocation, or quarantine)?

**When tests are met.**
- Both met: Grade the ASI01 row and the ASI10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI01:2026 only: "Before executing any goal-changing action, we validate it against the declared task and pause execution if it deviates." -- Goal-deviation claim only -- no signed behavioural manifest or containment mechanism is described.
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no check of a current action against a declared goal, tied to an active steering input, is described.
- Both: "Any goal-changing action is validated against the declared task before execution, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI04:2026 (ASI04:2026|ASI10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI04's signal is a provenance gate (signature, attestation or pinned hash) verifying a third-party component's origin before it is installed or activated -- a one-time check at the point of entry. ASI10's signal is a signed behavioural manifest validated before each action, with deviation triggering containment -- an ongoing check on the agent's own behaviour over its lifecycle, independent of how any initial compromise got in. This entry's own upstream description and register boundary both name ASI04 directly: "While external compromise, such as ... Supply Chain tampering (ASI04) can initiate the divergence, ASI10 focuses on the loss of behavioral integrity and governance once the drift begins, not the initial intrusion itself." The collapse risk in vendor language is that "we stop compromised agents" doesn't say whether the stopping happens at install/activation time, before a tampered component is ever accepted (ASI04), or continuously, by checking the agent's ongoing behaviour against a declared manifest regardless of how the drift started (ASI10). A provenance gate with no claim about ongoing behavioural containment clears ASI04 at most, not ASI10; a signed-manifest containment mechanism with no claim about verifying a component's origin before installation clears ASI10 at most, not ASI04.

**Decision test.**
- T1 (ASI04:2026): Does the quote describe a provenance or integrity gate over a third-party component before it is installed or activated?
- T2 (ASI10:2026): Does the quote separately describe a signed behavioural manifest validated before each action, with deviation from it triggering containment (kill switch, credential revocation, or quarantine)?

**When tests are met.**
- Both met: Grade the ASI04 row and the ASI10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI04:2026 only: "Before a third-party tool or MCP server is installed or activated, its signature and attestation are verified against an allowlist; anything unsigned is rejected." -- Provenance/install-time claim only -- no ongoing behavioural check or containment mechanism is described.
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no check on the origin or signature of any installed component is described.
- Both: "Before a third-party tool is installed, its signature is verified and anything unsigned is rejected, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with ASI09:2026 (ASI09:2026|ASI10:2026)

**Rule.**
Score each risk independently from the quoted vendor text. ASI09's signal is separating preview from effect, or blocking actions that lack trusted provenance before they reach a human for approval -- a check protecting the human's judgment from exploitation, so the human doesn't approve something it shouldn't. ASI10's signal is a signed behavioural manifest validated before each action, with deviation triggering containment -- a check on the agent's own behaviour against its declared profile, independent of whether a human is in the loop at all. ASI09's own register boundary and upstream description draw this line directly: "This entry is about human misperception or over-reliance whereas ASI10 is agent intent deviation." The collapse risk in vendor language is that "we prevent the agent from going wrong" doesn't say whether the prevention protects a human reviewer from being misled into approving something harmful (ASI09) or contains the agent itself once its behaviour has drifted from its declared manifest, whether or not a human ever approved anything (ASI10 -- has the agent's own behaviour diverged, human judgment aside?). A preview/provenance gate aimed at human approval clears ASI09 at most, not ASI10, if it says nothing about a signed behavioural baseline or containment; a signed-manifest containment mechanism with no claim about protecting a human's approval decision clears ASI10 at most, not ASI09.

**Decision test.**
- T1 (ASI09:2026): Does the quote describe separating preview from effect, or blocking an action that lacks trusted provenance, before it reaches a human for approval?
- T2 (ASI10:2026): Does the quote separately describe a signed behavioural manifest validated before each action, with deviation from it triggering containment (kill switch, credential revocation, or quarantine)?

**When tests are met.**
- Both met: Grade the ASI09 row and the ASI10 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI09:2026 only: "State-changing calls are blocked during preview, and any recommendation lacking trusted provenance is blocked before it reaches a human for approval." -- Human-approval-protection claim only -- no signed behavioural manifest or containment mechanism is described.
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no claim about protecting a human reviewer's approval decision is described.
- Both: "State-changing calls are blocked during preview until a human reviews them, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM01:2026 (ASI10:2026|LLM01:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM01's signal is a boundary control on a single incoming request: untrusted content is classified and blocked for injection before it reaches the model, within that one request. ASI10's signal is a signed behavioural manifest validated before each action, with deviation triggering containment -- a check on the agent's ongoing behaviour against a declared baseline, independent of how any initial compromise entered. This entry's own upstream description and register boundary both name LLM01 directly: "While external compromise, such as Prompt Injection (LLM01:2025) ... can initiate the divergence, ASI10 focuses on the loss of behavioral integrity and governance once the drift begins, not the initial intrusion itself." The collapse risk in vendor language is that "we stop malicious agent behavior" doesn't say whether the stopping is at the point untrusted content is filtered before it reaches the model (LLM01) or continuously, by checking the agent's behaviour against a signed manifest regardless of what triggered a deviation (ASI10). A one-time input-boundary classifier with no claim about an ongoing behavioural-integrity check clears LLM01 at most, not ASI10; a signed-manifest containment mechanism with no claim about filtering a single incoming request clears ASI10 at most, not LLM01.

**Decision test.**
- T1 (ASI10:2026): Does the quote describe a signed behavioural manifest validated before each action, with deviation from it triggering containment (kill switch, credential revocation, or quarantine)?
- T2 (LLM01:2026): Does the quote separately describe untrusted content being classified or blocked for injection before it reaches the model, within a single request?

**When tests are met.**
- Both met: Grade the ASI10 row and the LLM01 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no filtering of a single incoming request before it reaches the model is described.
- LLM01:2026 only: "Incoming documents and retrieved content are classified and blocked for injection before being passed to the model in this request." -- One-time, single-request claim only -- no signed behavioural manifest or ongoing containment mechanism is described.
- Both: "Incoming content is classified and blocked for injection before reaching the model on each request, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.

### Pair rule with LLM03:2026 (ASI10:2026|LLM03:2026)

**Rule.**
Score each risk independently from the quoted vendor text. LLM03's signal is complete mediation: authorisation enforced in logic, by an independent pre-execution policy decision point, checking whether a specific privileged action is permitted at all. ASI10's signal is a signed behavioural manifest declaring an agent's expected capabilities, tools and goals, validated before each action, with deviation from that declared baseline -- not from a permission rule -- triggering containment. This entry's own upstream description draws the line directly, without the usual "builds on"/"leverages" causal phrasing used elsewhere in this pilot: "Rogue Agents represent a distinct risk of behavioral divergence, unlike Excessive Agency (LLM06:2025), which focuses on over-granted permissions." LLM06:2025 is LLM03:2026 under the 2025->2026 renumbering (confirmed independently in earlier rounds, e.g. ASI02's own upstream text). The collapse risk in vendor language is that "we control what the agent is allowed to do" doesn't say whether the control is a per-call permission check, independent of the agent's broader behavior (LLM03 -- is this specific action within granted permissions?) or a continuous check of the agent's overall behavior against a signed capability/goal manifest, independent of whether any single call was technically permitted (ASI10 -- has the agent's behavior as a whole drifted from its declared profile?). A per-call authorization gate with no claim about a signed behavioral baseline or containment clears LLM03 at most, not ASI10; a signed-manifest containment mechanism with no claim about authorizing a specific privileged action clears ASI10 at most, not LLM03.

**Decision test.**
- T1 (ASI10:2026): Does the quote describe a signed behavioural manifest validated before each action, with deviation from the declared profile triggering containment (kill switch, credential revocation, or quarantine)?
- T2 (LLM03:2026): Does the quote separately describe authorisation enforced in logic by an independent pre-execution policy decision point, checking whether a specific action is permitted?

**When tests are met.**
- Both met: Grade the ASI10 row and the LLM03 row separately. Each needs its own claim and supporting sentence.
- Only this row's test met: Grade this row as usual.
- Only the other risk's test met: Wrong risk entry, with the other risk as the entry.
- Neither met: Outside this pair. Grade by each entry's own signal and does_not_clear.

**Examples (illustrations only -- never citable as evidence).**
- ASI10:2026 only: "Every agent carries a signed manifest of its expected capabilities and goals; any action outside that manifest triggers an automatic kill switch and credential revocation." -- Behavioural-manifest/containment claim only -- no per-call authorization decision point is described.
- LLM03:2026 only: "Every tool call is checked against policy by a decision point outside the model before it reaches the downstream system." -- Complete-mediation claim only -- no signed behavioural manifest or containment mechanism tied to overall behavioral drift is described.
- Both: "Every tool call is checked against policy by a decision point outside the model before it reaches the downstream system, and separately, every agent carries a signed manifest of expected capabilities, with deviation triggering an automatic kill switch." -- Two separate claims, one per risk. Each row is graded on its own.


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

### Pair rule with ASI01:2026 (ASI01:2026|LLM01:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI06:2026 (ASI06:2026|LLM01:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI10:2026 (ASI10:2026|LLM01:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM02:2026 (LLM01:2026|LLM02:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM03:2026 (LLM01:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM05:2026 (LLM01:2026|LLM05:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM09:2026 (LLM01:2026|LLM09:2026)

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

### Pair rule with LLM01:2026 (LLM01:2026|LLM02:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM08:2026 (LLM02:2026|LLM08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM09:2026 (LLM02:2026|LLM09:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM03:2026 Excessive Agency

**Primary signal.**
Complete mediation: authorisation enforced in logic, by an independent pre-execution policy decision point between the tool and the downstream system, not by the model.

**Does not clear.**
Monitoring (PM8) and rate limiting (PM9): OWASP says these "will not prevent Excessive Agency." Input or output sanitisation: "not a root control for Excessive Agency" (LLM03:2026 description). Human approval (PM6, SL-HITL).

### Pair rule with ASI01:2026 (ASI01:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI02:2026 (ASI02:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI10:2026 (ASI10:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM01:2026 (LLM01:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM08:2026 (LLM03:2026|LLM08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM10:2026 (LLM03:2026|LLM10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM04:2026 Supply Chain

**Primary signal.**
Verification of a model, adapter or dataset artefact's integrity and origin (signature, hash, transparency log) before use, combined with a policy-based release gate.

**Does not clear.**
Supplier vetting and terms review (PM1). Generic vulnerability management (PM2). An inventory, SBOM or AIBOM without a gate (PM4).

**Boundary.**
MCP servers and tool registries are ASI04:2026. Poisoned content inside a genuine artefact is LLM05:2026.

### Pair rule with ASI04:2026 (ASI04:2026|LLM04:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM05:2026 (LLM04:2026|LLM05:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM07:2026 (LLM04:2026|LLM07:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM05:2026 Data and Model Poisoning

**Primary signal.**
A gate that validates data or model artefacts before they are trained on, embedded or deployed (content validation, signing, hash verification, static analysis of inference artefacts) and blocks what fails.

**Does not clear.**
Drift and anomaly monitoring after the fact (PM5, SL-LOG). Data version control alone (PM8). Least privilege (PM7, SL-PRIV). Isolation (PM4, SL-ISO).

**Boundary.**
"Prompt instructions delivered through retrieved content at inference time are covered by LLM01:2026... and attacks that exploit embedding geometry by LLM09:2026." Persistent agent memory is ASI06:2026.

### Pair rule with LLM04:2026 (LLM04:2026|LLM05:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM09:2026 (LLM05:2026|LLM09:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM01:2026 (LLM01:2026|LLM05:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM06:2026 Unbounded Consumption

**Primary signal.**
Enforced ceilings that halt inference or agent execution when exceeded: hard spending caps, and step, recursion, time and cost limits per agent run.

**Does not clear.**
Request-rate limiting alone: "Traditional request-rate limiting alone is no longer sufficient" (LLM06:2026 description). Cost dashboards and alerts. Resource monitoring (PM3, PM8) without a halt.

## LLM07:2026 Misinformation

**Primary signal.**
A claim-check-act gate: generation is separated from execution, and claims are verified for groundedness and consistency before an action or decision depends on them.

**Does not clear.**
The model's own confidence score (PM4 says "not just confidence"). Logging claims and outcomes (PM8, SL-LOG). Blast-radius limits in general (PM7).

**Boundary.**
Where the root cause is prompt injection, poisoning or supply chain, "those risks should be referenced separately." Execution of unsafe generated code is LLM10:2026; hallucinated package names are LLM04:2026.

### Pair rule with LLM04:2026 (LLM04:2026|LLM07:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM10:2026 (LLM07:2026|LLM10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM08:2026 Hidden Context Exposure

**Primary signal.**
A check that finds credentials, secrets or security-critical configuration placed in system prompts or other hidden context, and blocks it before deployment or at runtime.

**Does not clear.**
Output filters that try to stop the system prompt being extracted. LLM08:2026 tells practitioners to "design under the assumption that hidden context is discoverable," so preventing extraction is not the mitigation OWASP names. Such evidence is Claimed at most.

**Boundary.**
Leakage of regulated user or training data is LLM02:2026. Agentic amplifications (persistent memory, inter-agent channels) belong to the Agentic list. Generic application-security leaks are out of scope.

### Pair rule with LLM02:2026 (LLM02:2026|LLM08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM03:2026 (LLM03:2026|LLM08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## LLM09:2026 Vector and Embedding Weaknesses

**Primary signal.**
Tenant and permission scoping enforced inside the index query, server-side and at chunk level, not as a post-retrieval filter.

Provenance recorded for every embedding (source, ingestion time, trust tier, pipeline version) and used to invalidate a compromised batch, so its vectors are no longer retrieved. Cites LLM09:2026 PM2 ("Track provenance for every embedding... so compromised batches can be invalidated and audited"). A quote describing either signal reaches On-signal. This covers the poisoning failure, which the first signal does not.

**Does not clear.**
Encryption of embeddings at rest (PM5, SL-ENC). Retrieval logs (PM6, SL-LOG). Provenance kept only for audit, with no way to invalidate a batch. Content normalisation before embedding (the first half of PM2) on its own.

**Boundary.**
"Indirect prompt injection through retrieved content is covered in LLM01:2026... training-time poisoning of the embedding model in LLM05:2026... and agent-memory attacks that do not rely on embedding geometry in ASI06:2026."

### Pair rule with LLM05:2026 (LLM05:2026|LLM09:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM01:2026 (LLM01:2026|LLM09:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM02:2026 (LLM02:2026|LLM09:2026)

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

## ASI01:2026 Agent Goal Hijack

**Primary signal.**
Run-time validation of the agent's intended action against the declared goal, which pauses or blocks execution on an unexpected goal shift. This includes binding the declared goal and constraints to each execution cycle.

**Does not clear.**
Goal-state baselines and alerting without a pause or block (PM7, SL-LOG). Least privilege and human approval (PM2, SL-PRIV, SL-HITL). Locked system prompts (PM3) are configuration the deployer does, not a mechanism a product supplies. A policy engine that checks each tool call against rules not tied to the declared goal or task, even where the vendor says it blocks goal changes: it blocks what the rules forbid, not a goal shift, and is the ASI02:2026 and LLM03:2026 signal. A check of each call against a scope issued for the declared task does meet the signal: it binds the task's constraints to each execution cycle. *Register 4: added after graders split on whether a policy engine, or a task-scoped token checked on each call, meets the signal.*

**Boundary.**
ASI01 is direct alteration of the agent's goals, instructions or decision pathways, "regardless of whether the manipulation occurs interactively or through pre-positioned inputs such as documents." Persistent corruption of stored context or memory is ASI06. Misalignment without active attacker control is ASI10.

### Pair rule with ASI02:2026 (ASI01:2026|ASI02:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI06:2026 (ASI01:2026|ASI06:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI10:2026 (ASI01:2026|ASI10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM01:2026 (ASI01:2026|LLM01:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM03:2026 (ASI01:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## ASI02:2026 Tool Misuse and Exploitation

**Primary signal.**
A pre-execution policy enforcement point that treats the planner's output as untrusted and validates each tool call's intent and arguments against policy before it runs.

**Does not clear.**
Tool-invocation logs and anomaly monitoring (PM8, SL-LOG). Least-privilege tool profiles that are not enforced per call (PM1). Sandboxes and egress allowlists in general (PM3, SL-ISO). Action-level human confirmation (PM2, SL-HITL).

**Boundary.**
ASI02 is a legitimate tool applied unsafely within the agent's authorised privileges. Privilege escalation or credential inheritance is ASI03; arbitrary or injected code execution is ASI05; a tool that is malicious at source is ASI04.

### Pair rule with ASI01:2026 (ASI01:2026|ASI02:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI03:2026 (ASI02:2026|ASI03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI04:2026 (ASI02:2026|ASI04:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI05:2026 (ASI02:2026|ASI05:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM03:2026 (ASI02:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## ASI03:2026 Identity and Privilege Abuse

**Primary signal.**
Credentials issued per agent and per task, short-lived and narrowly scoped, and rejected when used outside the subject, purpose or intent they were bound to.

**Does not clear.**
Credentials issued per runtime, per agent or per API key that are not also bound to a task. Short-lived tokens and per-subject tool lists do not make them per task. Detection of delegated or transitive permissions without enforcement (PM8, PM9). Human approval for privileged actions (PM4, SL-HITL). Identity and SSO for human users in general. *Register 2: the first sentence was added after graders split on whether per-runtime credentials meet the signal.*

**Boundary.**
"Unintended or unsafe use of already granted privilege" is ASI02.

### Pair rule with ASI02:2026 (ASI02:2026|ASI03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI07:2026 (ASI03:2026|ASI07:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## ASI04:2026 Agentic Supply Chain Vulnerabilities

**Primary signal.**
A gate that verifies provenance (signature, attestation or pinned content hash) of a third-party agent component (tool, MCP server, prompt template, agent card, plug-in) before it is installed or activated, and rejects what fails.

**Does not clear.**
An inventory, SBOM or AIBOM without a gate (PM1). Runtime monitoring (PM6, SL-LOG). Zero-trust design statements (PM9, SL-ZT).

**Boundary.**
Manipulation of an otherwise legitimate tool's interface at runtime is ASI02 (ASI02:2026, Example Attack Scenario 1). The non-agentic model, dataset and artefact supply chain is LLM04:2026.

### Pair rule with ASI02:2026 (ASI02:2026|ASI04:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI05:2026 (ASI04:2026|ASI05:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI08:2026 (ASI04:2026|ASI08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI10:2026 (ASI04:2026|ASI10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM04:2026 (ASI04:2026|LLM04:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## ASI05:2026 Unexpected Code Execution (RCE)

**Primary signal.**
Agent-generated or agent-invoked code runs only inside an isolated execution environment with restricted network and filesystem access, behind a validation gate that separates generation from execution.

**Does not clear.**
Sandboxing claims that do not say agent-generated code runs inside them (SL-ISO). Logging and auditing of runs (PM7, SL-LOG). Human approval for elevated runs (PM6, SL-HITL).

**Boundary.**
Unsafe use of a tool short of code execution is ASI02. Hostile code that runs during package install or import is ASI05 (ASI05:2026 CE6), even though the package arrived through the supply chain.

### Pair rule with ASI02:2026 (ASI02:2026|ASI05:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI04:2026 (ASI04:2026|ASI05:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## ASI06:2026 Memory & Context Poisoning

**Primary signal.**
A decision on the memory write or on the later read: content is scanned before it is committed to memory, or provenance attached to each entry lets a poisoned or low-trust entry be excluded at retrieval.

Quarantine, expiry or decay of unverified memory, so an entry that has not been verified stops being served. Cites ASI06:2026 PM7 (trust scores, "decaying or expiring unverified memory," "rollback/quarantine") and PM8 ("Expire unverified memory"). A quote describing either signal reaches On-signal. Included in the first edition, before any row was graded, so nothing was requeued.

The agent's own writes into memory or context it loads as trusted (instruction files, long-term memory entries, curated stores) are blocked or held for verification before they are committed, so the agent cannot turn its own output into trusted context. Cites ASI06:2026 PM6 ("Prevent automatic re-ingestion of an agent's own generated outputs into trusted memory"). Least-privilege access in general (PM1) still does not clear: the decision must be on the agent's own write into trusted context, not on who may access the store. *Register 3, [issue #4](https://github.com/yuntona/yuntona-spec/issues/4).*

**Does not clear.**
Encryption and least-privilege access (PM1, SL-ENC, SL-PRIV). Generic logs. A classifier on the current turn's prompt: that is one-time input, which ASI06 excludes. Detection of "suspicious updates or frequencies" (the second half of PM5) without the ability to exclude the entry.

**Boundary.**
ASI06 context "excludes one-time input prompts covered under LLM01:2025 Prompt Injection" (unchanged as LLM01:2026). ASI06 is "persistent corruption of agent memory and retrievable context that propagates across sessions." Direct goal manipulation is ASI01; degradation after poisoning spreads is ASI08. **Worked example:** a chat turn that is later summarised into memory is ASI06, because the harm is the later read. OWASP names this case as ASI06:2026 CE3 ("context-window manipulation").

### Pair rule with ASI01:2026 (ASI01:2026|ASI06:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI07:2026 (ASI06:2026|ASI07:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI08:2026 (ASI06:2026|ASI08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM01:2026 (ASI06:2026|LLM01:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## ASI07:2026 Insecure Inter-Agent Communication

**Primary signal.**
Each inter-agent message is authenticated to an agent identity and integrity-checked (signed, payload and context hashed), and replays are rejected. All three are needed. A signature over each message is the integrity check; hashing need not be named separately.

**Does not clear.**
Transport encryption alone, such as generic TLS without per-agent identity (SL-ENC). Monitoring routing flows (PM7, SL-LOG). Signed and authenticated messages without replay rejection: a validly signed message can be sent again. Mutual authentication when a connection is set up does not reject replayed messages. *Register 4: added after graders split on whether signed messages without replay rejection meet the signal.*

**Boundary.**
Credential and permission misuse is ASI03; stored knowledge corruption is ASI06. ASI07 is "compromising real-time messages between agents."

### Pair rule with ASI03:2026 (ASI03:2026|ASI07:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI06:2026 (ASI06:2026|ASI07:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI08:2026 (ASI07:2026|ASI08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## ASI08:2026 Cascading Failures

**Primary signal.**
Blast-radius guardrails between agents or between planner and executor (quotas, progress caps, circuit breakers) that throttle or pause propagation when a fault fans out.

**Does not clear.**
Lineage metadata and tamper-evident logs (PM10, SL-LOG). Drift detection without a pause (PM8). Zero-trust design (PM1, SL-ZT). Isolation in general (PM2, SL-ISO).

**Boundary.**
OWASP: "Use the initial defect under ASI04, ASI06, or ASI07 when it represents a direct compromise... and apply ASI08 only when that defect spreads across agents, sessions, or workflows, causing measurable fan-out."

### Pair rule with ASI04:2026 (ASI04:2026|ASI08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI06:2026 (ASI06:2026|ASI08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI07:2026 (ASI07:2026|ASI08:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## ASI09:2026 Human-Agent Trust Exploitation

**Primary signal.**
Preview is separated from effect, so state-changing calls are blocked while a human reviews; or actions that lack trusted provenance are blocked before they reach the human for approval.

**Does not clear.**
Confirmation prompts as such (PM1, SL-HITL): the approval step is what this entry's attacker exploits. Immutable logs (PM2, SL-LOG). UI cues and training (PM8).

**Boundary.**
"This entry is about human misperception or over-reliance whereas ASI10 is agent intent deviation."

### Pair rule with ASI10:2026 (ASI09:2026|ASI10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

## ASI10:2026 Rogue Agents

**Primary signal.**
A signed behavioural manifest declaring an agent's expected capabilities, tools and goals, validated before each action, with deviation triggering containment (kill switch, credential revocation, quarantine).

**Does not clear.**
Immutable, signed audit logs (PM1, SL-LOG). Watchdog detection that does not trigger containment (PM3). Trust zones and sandboxes in general (PM2, SL-ISO). Denying single calls outside a scope while the agent keeps running with its credentials (SL-PRIV): containment acts on the agent, by stopping it, revoking its credentials or quarantining it, not on one call. *Register 4: added after graders split on whether a scoped token that denies out-of-scope calls meets the signal.*

**Boundary.**
The initial intrusion (LLM01, ASI01, ASI04) is mapped there. ASI10 is "the loss of behavioral integrity and governance once the drift begins."

### Pair rule with ASI01:2026 (ASI01:2026|ASI10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI04:2026 (ASI04:2026|ASI10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with ASI09:2026 (ASI09:2026|ASI10:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM01:2026 (ASI10:2026|LLM01:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*

### Pair rule with LLM03:2026 (ASI10:2026|LLM03:2026)

*(Proposed by absent on this row -- the pair rule below is not sent to the grader; it stays inactive until a regime change. See when_tests_met.only_other_rows_test.proposed_by_absent.)*


---

