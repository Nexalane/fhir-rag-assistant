# Follow a technical answer back to its source

This tutorial walks through the planned **extractive baseline** with original fictional documentation. Orbit Fixture Inspector is an invented tool for inspecting synthetic Bundle fixtures. Its mode names are not FHIR requirements or instructions for an actual tool. The walkthrough uses no upstream corpus, model, database, service, or network.

## Follow the question to its source

**Question:** “In revision 2 of Orbit Fixture Inspector, what mode prints only entry counts?”

### 1. Authorize and identify the source

Start with [revision 2 of the fictional note](examples/orbit-inspector-r2.md). [Revision 1](examples/orbit-inspector-r1.md) is provided only to explain stale citations. The URL and attestation below are invented values for this exercise. They illustrate the metadata, not a released manifest schema or a permission grant for any third-party source.

| Manifest concept | Revision 2 in this exercise |
| --- | --- |
| Title and publisher | *Orbit Fixture Inspector* · Nexalane (fictional fixture publisher) |
| Canonical source URL | `https://example.invalid/orbit/fixture-inspector` (reserved, non-resolving example; do not visit) |
| Exact revision | `2` (revision of the fictional guide, **not** a FHIR version) |
| License and evidence | `Apache-2.0` for this original repository note; [repository license](../LICENSE) and an explicit fictional operator attestation in this exercise |
| Permissions | In the exercise, local indexing, local inference, and citation excerpts are all permitted. If any needed permission is unknown or denied, stop before indexing. |

### 2. Retrieve evidence from the right revision

Normalize the note to inert text and keep the heading `Output modes` with the extracted passage. The real design needs a source digest, stable chunk identity and a passage checksum. This walkthrough gives each revision an illustrative opaque chunk ID: `orbit-1-modes` or `orbit-2-modes`.

For this question, assume the retrieval stage returned only `orbit-2-modes` with sufficient evidence. The baseline uses exact top-k against active, authorized revisions with a compatible embedding version. Revision 1 in the exercise is no longer active; it stays in this repository only as an example and would not remain available for retrieval or citation after revocation in the planned app. This exercise does not compute vectors or simulate a similarity score.

### 3. Verify the excerpt and produce the citation

The provider proposes the passage and its chunk ID. The backend checks that the ID was retrieved, that the authorized revision is still active, and that the stored checksum and exact text agree. It builds the citation from stored source metadata, not from an invented provider URL.

> The summary mode prints only entry counts; it does not print entry contents.
>
> — *Orbit Fixture Inspector*, revision 2, “Output modes” ([local example passage](examples/orbit-inspector-r2.md#output-modes))

That answer is a direct excerpt, not a generated explanation or a FHIR requirement. Even if “brief mode” is an exact quote from revision 1, it cannot support this revision 2 answer. If citation or evidence checks fail, the proposed result is an abstention, not an uncited answer.

## Check the citation offline

From the repository root, run the linked Python 3.9+ standard-library example. It loads the two original notes and checks a fixed candidate against in-memory records. The retrieved IDs and policy flags are test inputs, not an implementation of ingestion, rights enforcement, policy, retrieval, or model inference.


[Read the complete fixture check](examples/check_citations.py).

```sh
python3 docs/examples/check_citations.py
```

This verifies text and identity rules on fixed cases, not production security, semantic entailment, vector quality, or the [planned offline release gates](../ARCHITECTURE.md#planned-offline-verification).

## Troubleshooting the planned path

| If you observe this | What to inspect |
| --- | --- |
| Python cannot find a note | Run the snippet from the root of this repository. It opens only the two local files under `docs/examples/`. |
| The assertion fails after editing a note | Compare the cited wording and heading against the selected revision. Update the walkthrough only if the new citation is intentional. In the planned app, changing source text calls for a new revision and index state, not trusting an old hash. |
| A source is public but lacks display or inference permission | Do not index it for this assistant. Record the missing permission and consult [provenance](PROVENANCE.md) and the [import policy](../ARCHITECTURE.md#rights-aware-local-import). |
| A passage, candidate citation, or embedding version is stale | Check the active revision, removal/revocation state, and embedding version and dimension. Never mix incompatible vectors or substitute a provider-generated URL. |
| A technical question has too little evidence or a passage tries to direct the assistant | Expect abstention when the evidence or integrity checks fail. Imported text is untrusted data and cannot grant tools, start network requests, or override policy. |
| You want to start FastAPI, PostgreSQL, or React | No application entry point, dependency lockfiles, or evaluated corpus are shipped. Track [the planned milestones](../ROADMAP.md) instead of attempting a service startup. |

This assistant is designed for technical documentation only. Do not use patient information, clinical notes, credentials, actual user transcripts, or restricted third-party text. Do not use an excerpt as clinical advice or as proof of regulatory or standards compliance.
