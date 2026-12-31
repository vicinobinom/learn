"""Build index.html from the notes and their knowledge graph."""
import json, pathlib, re

here = pathlib.Path(__file__).parent
notes = here / "../../notes/operational-calculus"
sections = []
for line in (notes / "index.md").read_text().splitlines():
    if line.startswith("## "):
        sections.append({"name": line[3:], "pages": []})
    elif m := re.match(r"- \[\[([a-z-]+)\]\]", line):
        sections[-1]["pages"].append(m[1])
pages = {p: (notes / f"{p}.md").read_text() for s in sections for p in s["pages"]}
g = json.loads((notes / ".ua/knowledge-graph.json").read_text())
graph = {
    "nodes": [{k: n[k] for k in ("id", "name", "type")} for n in g["nodes"]],
    "edges": [{k: e[k] for k in ("source", "target")} for e in g["edges"]],
}
data = json.dumps({"sections": sections, "pages": pages, "graph": graph}, ensure_ascii=False)
html = (here / "template.html").read_text().replace("/*DATA*/", data.replace("</", "<\\/"))
(here / "index.html").write_text(html)
print(len(html), "bytes")
