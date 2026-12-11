"""Static manifest and source foundation checks; not Godot runtime qualification."""
import json
from pathlib import Path
from assets import load_manifest, verify

ROOT = Path(__file__).resolve().parents[1]

def require(condition, message):
    if not condition:
        raise ValueError(message)

def main():
    m = load_manifest()
    assets = {a["id"]: a for a in m["assets"]}
    p = json.loads((ROOT / "content/pilot.json").read_text(encoding="utf-8"))
    require(p["version"] == 1, "unknown pilot schema")
    views = {v["id"]: v for v in p["views"]}
    require(len(views) == len(p["views"]), "duplicate view IDs")
    require(p["start"] in views, "missing start view")
    for view in views.values():
        require(view["asset"] in assets, "unknown view asset")
        targets = [e["to"] for e in view["exits"]]
        require(len(targets) == len(set(targets)), "duplicate destination")
        for target in targets:
            require(target in views, "dangling exit")
            require(view["id"] in [e["to"] for e in views[target]["exits"]], "unpaired reference link")
    reached, pending = set(), [p["start"]]
    while pending:
        v = pending.pop()
        if v not in reached:
            reached.add(v)
            pending.extend(e["to"] for e in views[v]["exits"])
    require(reached == set(views), "unreachable views")
    a, b = assets["filter_amber"], assets["filter_smoke"]
    require((a["width"], a["height"]) == (b["width"], b["height"]), "filter canvas mismatch")
    present = 0
    for item in assets.values():
        path = ROOT / item["local"]
        if path.exists():
            verify(path.read_bytes(), item)
            present += 1
    for name in ["README.md", "AGENTS.md", "project.godot", "scenes/reference_viewer.tscn",
                 "scripts/reference_state.gd", "scripts/reference_viewer.gd", "LICENSE_STATUS.md"]:
        require((ROOT / name).is_file(), "missing required file: " + name)
    print(f"PASS static graph: {len(views)} views, {len(assets)} pinned assets, {present} local assets verified")
    print("Godot import, runtime, exports and visual qualification are not covered by this check.")

if __name__ == "__main__":
    main()
