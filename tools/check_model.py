"""Check the source-line rule in mental-model/: every item points to a listed source, every reference to an item exists."""
import pathlib, re, sys

d = pathlib.Path(__file__).resolve().parent.parent / "mental-model"
sources = set(re.findall(r"^\| (S\d+) \|", (d / "source-map.md").read_text(), re.M))
items, errors = set(), []
for line in (d / "extraction-log.md").read_text().splitlines():
    if not line.startswith("- E"):
        continue
    m = re.match(r"- (E\d+) \[(S\d+)[^\]]*\] \S", line)
    if not m:
        errors.append(f"item without a source pointer: {line}")
        continue
    if m[1] in items:
        errors.append(f"{m[1]} appears twice")
    items.add(m[1])
    if m[2] not in sources:
        errors.append(f"{m[1]} cites unknown source {m[2]}")
for name in ["mental-model.md", "cue-strategy.md", "decision-model.md", "judgment-criteria.md", "build-report.md"]:
    for ref in set(re.findall(r"\bE\d+\b", (d / name).read_text())) - items:
        errors.append(f"{name} cites {ref}, which is not in the extraction log")
print("\n".join(errors) or f"ok: {len(items)} items, {len(sources)} sources")
sys.exit(bool(errors))
