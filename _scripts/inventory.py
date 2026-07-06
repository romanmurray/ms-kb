import os, re, sys

VAULT = "ms-kb-vault"

counts = {}
untyped = []
no_fm = []
for root, dirs, files in os.walk(VAULT):
    parts = root.split(os.sep)
    if "90-Templates" in parts or ".obsidian" in parts:
        continue
    for f in files:
        if not f.endswith(".md"):
            continue
        p = os.path.join(root, f)
        with open(p, "r", encoding="utf-8") as fh:
            text = fh.read()
        m = re.match(r"^---\r?\n(.*?)\r?\n---", text, re.DOTALL)
        if not m:
            no_fm.append(p)
            continue
        fm = m.group(1)
        tm = re.search(r"^type:\s*(.+?)\s*$", fm, re.MULTILINE)
        if not tm:
            untyped.append(p)
            continue
        t = tm.group(1).strip()
        counts.setdefault(t, []).append(p)

for t in sorted(counts):
    print(f"{t}: {len(counts[t])}")
print()
print("no frontmatter:", len(no_fm))
for p in no_fm:
    print("  ", p)
print("typed missing:", len(untyped))
for p in untyped:
    print("  ", p)

# also print file lists per type
print()
print("=== FILE LISTS ===")
for t in sorted(counts):
    print(f"\n--- {t} ---")
    for p in sorted(counts[t]):
        print(" ", os.path.relpath(p, VAULT))
