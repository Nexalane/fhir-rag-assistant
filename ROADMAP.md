# Roadmap

All milestones are **planned**; there are no dates or completion claims.

| Milestone ID | Deliverable | Exit gate |
| --- | --- | --- |
| foundation | Local data/provider boundaries and rights manifest | Manifest rules and provenance documented; no external provider enabled; exact dependencies and notices reviewed |
| mvp | Local ingest, pgvector retrieval, citation-checked FastAPI API and React UI | Offline test/eval passes with original synthetic fixtures and a deterministic provider; denied rights and fabricated citations are rejected; technical-only guidance visible |
| extension | Review model and indexing options | Separate decision on model/data terms, egress, embedding migrations and evaluation; not part of MVP |

Out of scope: live crawling, patient records, medical guidance, EHR/FHIR write access, interoperability certification, multi-tenancy, and remote model calls in MVP. See [backlog.json](backlog.json) for planned issue ordering and acceptance gates.
