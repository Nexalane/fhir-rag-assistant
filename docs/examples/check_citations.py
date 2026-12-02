"""Offline documentation fixture: not an implementation of the proposed application."""
from hashlib import sha256
from pathlib import Path


def digest(text):
    return sha256(text.encode("utf-8")).hexdigest()


def record(revision, active):
    path = Path(f"docs/examples/orbit-inspector-r{revision}.md")
    header, passage = path.read_text(encoding="utf-8").split("## Output modes\n", 1)
    title, text = header.removeprefix("# ").strip(), passage.strip()
    return dict(title=title, revision=revision, section="Output modes", text=text,
                checksum=digest(text), active=active)


old_id, new_id = "orbit-1-modes", "orbit-2-modes"
stored = {old_id: record(1, False), new_id: record(2, True)}


def verify(chunk_id, excerpt, retrieved, *, technical=True, evidence=True):
    if not (technical and evidence and chunk_id in retrieved):
        return None
    row = stored.get(chunk_id)
    if row is None or not row["active"] or digest(row["text"]) != row["checksum"]:
        return None
    if not excerpt or excerpt not in row["text"]:
        return None
    return row["title"], row["revision"], row["section"]


allowlist = {new_id}
excerpt = "The summary mode prints only entry counts; it does not print entry contents."
assert verify(new_id, excerpt, allowlist) == ("Orbit Fixture Inspector", 2, "Output modes")
assert verify(new_id, excerpt.replace("summary", "brief"), allowlist) is None
assert verify("unknown-id", excerpt, allowlist) is None
# Even a stale allowlist cannot make the inactive revision eligible.
assert verify(old_id, stored[old_id]["text"], {old_id, new_id}) is None
assert verify(new_id, excerpt, allowlist, evidence=False) is None
assert verify(new_id, excerpt, allowlist, technical=False) is None
# Simulate a changed passage with the original indexed checksum.
stored[new_id]["text"] += " Extra sentence."
assert verify(new_id, excerpt, allowlist) is None
print("Verified revision 2; rejected altered, unknown, revoked, weak, and out-of-scope cases.")
