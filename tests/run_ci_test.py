#!/usr/bin/env python3
"""CI verification for graphpinn-gatv2-phytochem."""
import ast, csv, json, py_compile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

def main():
    py_files = sorted(ROOT.rglob("*.py"))
    for p in py_files:
        py_compile.compile(str(p), doraise=True)
    print(f"[OK] py_compile passed on {len(py_files)} Python files")

    csv_p = ROOT / "data" / "obj4_admet_1247.csv"
    with open(csv_p, "r", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    assert len(rows) == 1247, f"Expected 1247 rows, got {len(rows)}"
    print(f"[OK] Verified {csv_p.name} ({len(rows)} rows, columns={list(rows[0].keys())[:6]})")

    nb = ROOT / "notebooks" / "02_Molecular_GraphPINN_GATv2_and_QPSO_GWO_Swarm_Colab.ipynb"
    data = json.loads(nb.read_text(encoding="utf-8"))
    assert data.get("nbformat") == 4
    code_cells = [c for c in data["cells"] if c["cell_type"] == "code"]
    for idx, cell in enumerate(code_cells):
        src = cell["source"]
        if isinstance(src, str):
            src = src.splitlines(keepends=True)
        cleaned = [
            (l[:len(l)-len(l.lstrip())] + "pass\n") if l.lstrip().startswith(("!", "%")) else l
            for l in src
        ]
        ast.parse("".join(cleaned), filename=f"{nb.name}#cell{idx}")
    print(f"[OK] Validated Colab notebook ({len(code_cells)} code cells)")

if __name__ == "__main__":
    main()
