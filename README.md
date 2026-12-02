# Nexalane FHIR RAG Assistant

**Status: Planned — design and backlog only.** No application, model, corpus, test results or hosted service is published here.

A local-first retrieval-augmented generation (RAG) assistant for developers reading FHIR R4 and interoperability documentation. The planned stack is Python/FastAPI, PostgreSQL with pgvector, and React with TypeScript. Answers are intended to cite passages from a locally imported, explicitly authorized corpus and to abstain when evidence is inadequate.

For technical documentation questions only. Do not enter patient information, clinical notes, credentials or other sensitive material. Not for diagnosis, treatment, clinical workflows, or verification of regulatory or standards compliance.

- [Architecture and data boundaries](ARCHITECTURE.md)
- [Roadmap](ROADMAP.md) · [machine-readable backlog](backlog.json)
- [Design decisions](docs/adr/README.md) · [licenses and naming](docs/PROVENANCE.md)

Original repository material is licensed under [Apache-2.0](LICENSE). HL7 and FHIR are marks of HL7 International; this project is independent and is not endorsed by HL7.
