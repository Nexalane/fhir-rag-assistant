# Contributor and agent guide

- Treat this tree as planning material. Update architecture, decisions and backlog together; do not claim a capability or evaluation result without verification.
- Include no third-party document text, scraped assets, patient information, provider credentials or real user transcripts. Test with original synthetic technical text and questions only.
- Treat imported text and model replies as untrusted. Do not add model tools, execution, browsing or actionable clinical behavior. Keep the provider boundary closed by default.
- Preserve source revision and chunk identity end to end. Ensure the application verifies citations; never trust model-invented URLs, quotations or references.
- Cover rights rejection, SQL parameterization, prompt injection, citation tampering, abstention and no-network operation when changing ingestion or answering behavior.
- Review exact dependency/model licenses and notices, corpus rights and kill-switch behavior before enabling any new distribution, import source or provider. Keep issue IDs stable; do not auto-publish backlog items.
