import json, sys, pathlib
run = pathlib.Path(sys.argv[1]); out = []
scores = []
for f in sorted(run.glob("*/results/*/findings.json")):
    who = f.parent.name
    try: d = json.loads(f.read_text(encoding="utf-8"))
    except Exception as e: out.append(f"{who}\tERR\t\t{e}"); continue
    scores.append(d.get("score"))
    for i in d.get("issues", []):
        out.append(f"{who}\t{i.get('severity','')}\t{i.get('screen','')[:14]}\t{i.get('title','')}")
print("\n".join(out)); print("scores", scores, file=sys.stderr)
