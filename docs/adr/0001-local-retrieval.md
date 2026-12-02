# ADR 0001: Local rights-aware import and PostgreSQL retrieval

**Status:** Proposed

**Decision:** Use an operator-supplied manifest and local text files. Use PostgreSQL/pgvector for content, provenance, state and exact nearest-neighbor retrieval in the small MVP corpus.

**Alternatives:** Crawling public docs trades convenience for rights, mutability, and reproducibility risk. An in-memory index makes demos easy but lacks durable revision/revocation state. A hosted vector store adds credentials and external data transfers; approximate indexes are deferred until corpus size warrants them.

**Consequences:** Operators must verify rights and select revisions. PostgreSQL adds a local service but can transact metadata and vector changes together, making duplicate import and revocation tests tractable.
