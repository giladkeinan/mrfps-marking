# Packs every data/*.json into data/bundle.js so index.html opens with a double-click.
# Re-run after changing any file in data/:  python build-bundle.py
import json, pathlib

root = pathlib.Path(__file__).resolve().parent
data = {}
for f in sorted((root / "data").glob("*.json")):
    data[f.stem] = json.loads(f.read_text(encoding="utf-8"))

js = "window.MRFPS_DATA=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n"
(root / "data" / "bundle.js").write_text(js, encoding="utf-8")
print(f"bundle.js: {len(data)} files")
