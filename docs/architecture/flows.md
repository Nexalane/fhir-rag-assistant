# FHIR RAG — target architecture views

See the [architecture overview](../../ARCHITECTURE.md) and [full-MVP gates](full-mvp.md) for phase boundaries. These are plans, not a deployed system.

### Document ingestion and indexing

```mermaid
flowchart LR
  O([Local operator]) --> M[Manifest with source, version and rights]
  M --> A[Allowlisted format and bounded parser]
  A --> N[Normalize to inert text and section paths]
  N --> C[Deterministic chunk IDs]
  C --> E[Local embedding provider]
  C --> D[(Source and revision metadata)]
  E --> I[(Versioned pgvector index)]
  A -->|Unsupported, unlicensed or invalid| S[Skip with safe reason]
```

### Retrieval and citation sequence

```mermaid
sequenceDiagram
  participant U as React UI
  participant P as FastAPI policy
  participant V as PostgreSQL pgvector
  participant L as Local answer adapter
  U->>P: Technical question and optional version
  P->>V: Versioned embedding and corpus filter
  V-->>P: Active chunk IDs and passages
  P->>L: Bounded untrusted passages
  L-->>P: Draft answer plus opaque citation IDs
  P->>P: Check allowlist, hashes and support
  P-->>U: Verified sources or abstention
```

### Provider architecture

```mermaid
flowchart LR
  Q[Query or indexing use case] --> E[Embedding interface]
  Q --> A[Answer interface]
  E --> T[Deterministic test adapter]
  E --> S[Reviewed local embedding runtime]
  A --> X[Extractive test adapter]
  A --> Y[Loopback local inference runtime]
  R[Remote provider opt-in] -. Deferred .- A
```

### Trust and deployment boundary

```mermaid
flowchart LR
  F[External technical files untrusted] -->|Operator imports files| C[Local restricted CLI]
  subgraph B[Loopback only deployment]
  C --> D[(Pinned PostgreSQL and pgvector)]
  U[Static React UI] --> P[FastAPI]
  P --> D
  P --> L[Local inference process]
  end
  P -->|Quoted data and verified citations| U
  X[Network and tool privileges absent] -. Applies to model .- L
```
