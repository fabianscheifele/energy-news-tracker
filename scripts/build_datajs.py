"""Erzeugt data.js aus data.json, damit index.html auch per Doppelklick (file://) funktioniert."""
import json
from pathlib import Path
root = Path(__file__).resolve().parent.parent
d = json.loads((root / "data.json").read_text(encoding="utf-8"))
(root / "data.js").write_text("// Automatisch aus data.json erzeugt, damit index.html auch per Doppelklick funktioniert.\nwindow.DASHBOARD_DATA="
                              + json.dumps(d, ensure_ascii=False) + ";\n", encoding="utf-8")
print("data.js geschrieben")
