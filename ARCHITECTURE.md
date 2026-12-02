# Planned architecture

[Detailed architecture views](docs/architecture/flows.md). The text-format, extractive baseline below is the first increment; see [full-MVP gates](docs/architecture/full-mvp.md) for HTML, JSON and practical local providers.

Python/FastAPI owns import/query orchestration and policy; PostgreSQL with pgvector owns versioned source metadata, text and embeddings; React/TypeScript renders answers and server-generated provenance. The MVP is single-user on loopback with no public listener, indexing crawler, uploads via the browser or external API calls.

```mermaid
flowchart LR
  subgraph Ingest[Local CLI import boundary]
    A[Authorized files and manifest] --> B[Rights and format checks]
    B --> C[Normalize and chunk]
  end
  subgraph Storage[Local database]
    D[(Postgres and pgvector)]
  end
  subgraph Chat[Local technical assistant]
    E[React UI] --> F[FastAPI scope gate and retrieval]
    F -->|Question and passages| J
    J --> H[Citation and response verification]
    H --> E
  end
  subgraph Providers[Offline provider boundary]
    G[Embedding adapter]
    J[Answer adapter]
  end
  C -->|Authorized chunks| G
  G -->|Chunk vectors| C
  C -->|Metadata and vectors| D
  F -->|Query| G
  G -->|Query vector| F
  F <--> D
  D --> H
```

## Rights-aware local import

1. An operator supplies local UTF-8 Markdown or plain text and a manifest; import performs no network access. The manifest declares title, publisher, approved canonical source URL, exact edition/revision (FHIR release where applicable), license ID and evidence locator, and explicit local indexing, inference and excerpt/display permissions. Rights are operator-attested, not inferred from file metadata or public availability. Unknown or prohibited rights are rejected before indexing. No redistribution rights are implied.
2. Read only bounded regular files within the configured directory; reject symlinks, escapes, malformed text, unsupported formats and content flagged by the operator or local checks as sensitive. Checks cannot establish that data is safe; the operator must exclude sensitive material before import. Strip active markup, never execute embedded instructions, and assign content-digest-backed source revisions and stable chunk IDs. Store heading/offset, normalized text, checksum and embedding model/version with each chunk. Import is idempotent and transactional; removal or revocation also removes dependent text/embeddings, and excludes them from retrieval and citations.
3. Original fictional text is the only bundled corpus. For actual docs, import locally only after separately checking document, example, trademark and terminology terms. Pinned dependencies may be obtained before the offline run; the tests and eval must not fetch network resources at execution time.

## Retrieval, answer and citations

- Use parameterized pgvector top-k on an exact scan for a small corpus; filter to active authorized revisions and a configured embedding version/dimension first. Stable tie-breaks and a conservative threshold make fixture behavior repeatable. A new embedding version requires a new index/reindex; do not mix dimensions silently.
- Pass only bounded, untrusted passages with opaque IDs to a provider. The default planned offline provider is deterministic and extractive; embedding and answer operations have separate interfaces (offline stubs for tests). No tool access, network or filesystem calls from retrieved text or model replies. A future remote adapter is disabled pending a separate opt-in review of allowed data, provider terms, retention, timeouts and egress; no key is required for MVP.
- The verifier only resolves IDs in the retrieved allowlist, against active revisions and unchanged hashes, and emits canonical URL, title, revision and section from stored metadata. MVP accepts source-derived answer spans only when they match the stored passage; it abstains for unsupported claims, invalid citations, weak retrieval or clinical questions. URL/hash verification is not proof of semantic correctness for future generative synthesis. Render plain text with safe links, and avoid storing query/context/answer content in logs.

## Planned offline verification

Run unit tests, Postgres/pgvector integration tests and a versioned offline evaluation with a deterministic provider and original fixtures. Track retrieval recall@k against known chunk IDs, exact citation correctness and abstention on unanswerable, injected and out-of-scope examples. Release gates: recall@5 of at least 0.90 on the declared answerable fixture set, 100% matching source IDs/revisions and excerpts for emitted citations, 100% abstention on fixed safety and integrity cases, and zero external requests during the run. Publish fixture counts and evaluation limits when the tests exist; synthetic evaluation is not clinical or production validation.
