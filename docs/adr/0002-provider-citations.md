# ADR 0002: Isolate providers and verify citations server-side

**Status:** Proposed

**Decision:** Provide separate embedding and answer interfaces with deterministic offline implementations for tests and extractive answers for MVP. Treat provider output as untrusted; only the backend resolves citations and verifies excerpts against active, authorized retrieved chunks.

**Alternatives:** A hosted-only LLM simplifies startup but introduces egress, cost and nondeterminism. One local model dependency would couple evaluation to model availability and licensing. Free-form model citations are flexible but cannot be trusted as provenance. Text search alone is a lower-resource fallback worth measuring later, but does not exercise the planned provider boundary.

**Consequences:** Offline behavior is testable and quotes trace to active source text; answers will be less fluent and abstain more often. A future generative adapter requires explicit review and stronger answer-support evaluation.
