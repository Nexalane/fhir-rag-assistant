![Nexalane FHIR RAG Assistant — from authorized technical documents to verified citations or abstention](docs/assets/hero.svg)

# Nexalane FHIR RAG Assistant

[![Stage: Design only](docs/assets/status.svg)](ARCHITECTURE.md)

**Status: Design and backlog only.** No application, model, indexed corpus, evaluation result, or hosted service is published. The [citation walkthrough](docs/synthetic-citation-walkthrough.md) uses original fictional documentation; it does not require an app, model, or database.

This project designs a local-first retrieval-augmented generation (RAG) assistant for developers reading FHIR R4 and interoperability documentation. The first planned increment is extractive: it retrieves from explicitly authorized local files, quotes the evidence, and shows its source revision and section. When the evidence does not support an answer, the assistant abstains rather than guessing.

## Try the documentation fixture

From the repository root with Python 3.9+ (no install, service or network):

```sh
python3 docs/examples/check_citations.py
```

Expect the revision 2 quote to pass and the altered, revoked and out-of-scope examples to be rejected. This tests citation rules on fixed records, not retrieval quality.

## Start here

1. **Documentation readers:** [Follow one question to its citation](docs/synthetic-citation-walkthrough.md#follow-the-question-to-its-source), then see why the same answer cannot cite a revoked revision.
2. **Implementers:** Read the [rights-aware import design](ARCHITECTURE.md#rights-aware-local-import) and [retrieval and citation contract](ARCHITECTURE.md#retrieval-answer-and-citations), then use the [roadmap](ROADMAP.md) and [backlog](backlog.json) for implementation gates.
3. **Reviewers:** Try the [offline citation check](docs/synthetic-citation-walkthrough.md#check-the-citation-offline), then compare it with the [planned evaluation](ARCHITECTURE.md#planned-offline-verification). The walkthrough is not that evaluation.

## How the planned pieces fit together

![Planned local RAG pipeline: a rights-checked import feeds versioned PostgreSQL and pgvector retrieval; FastAPI checks candidate answer evidence before React renders a citation or abstention](docs/assets/evidence-flow.svg)

| Planned component | Responsibility |
| --- | --- |
| Local CLI import | Check an operator-supplied rights manifest before indexing; normalize authorized Markdown or plain text into versioned chunks. No crawler or browser upload. |
| PostgreSQL and pgvector | Keep active revisions, chunk text and checksums, and versioned embeddings. Retrieve only eligible revisions with the configured embedding version. |
| FastAPI and offline provider interfaces | Gate technical questions, retrieve bounded passages, and ask an offline answer adapter for a candidate excerpt. The backend verifies citation IDs and passage integrity; the provider cannot supply authoritative URLs. |
| React and TypeScript | Render plain text, server-generated provenance, and explicit abstentions. No active markup from sources or providers. |

The baseline design is single-user on loopback. Embedding and answer providers are separate; the deterministic, extractive baseline does not need a large language model, API key, or external runtime requests. Broader input formats and practical local model adapters are design work, not baseline capabilities. Remote providers are outside the current baseline.

## UI concept — not implemented

![Proposed evidence review: a synthetic technical question, an extractive answer and the revision-two source passage.](docs/assets/evidence-concept.svg)

If the revision is revoked, abstain instead of quoting. This design preview uses invented data and illustrates the [worked example](docs/synthetic-citation-walkthrough.md); it is not a screenshot of a running product.

## Scope and license

Use original synthetic technical text and questions for demonstrations. Do not enter patient records, clinical notes, credentials, or other sensitive material. This is not for diagnosis, treatment, clinical workflows, or verification of regulatory or standards compliance.

- [Architecture decisions](docs/adr/README.md) explain the local retrieval and provider boundaries.
- [Provenance and naming](docs/PROVENANCE.md) explains why publicly readable documents are not automatically eligible for import or redistribution.

Original repository material is licensed under [Apache-2.0](LICENSE). HL7 and FHIR are marks of HL7 International; this project is independent and is not endorsed by HL7.

[Contribute](https://github.com/Nexalane/.github/blob/main/CONTRIBUTING.md) · [Report a security concern](https://github.com/Nexalane/.github/blob/main/SECURITY.md) · [About Nexalane](https://minh-vuong.de/nexalane/)
