"""Hydrate only exact pinned development art; no third-party packages."""
import hashlib
import json
import re
import struct
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "assets" / "manifest.json"

def verify(data, item):
    if len(data) != item["bytes"]:
        raise ValueError("unexpected byte length")
    header = ("blob %d\0" % len(data)).encode("ascii")
    if hashlib.sha1(header + data).hexdigest() != item["git_blob"]:
        raise ValueError("Git blob SHA mismatch")
    if len(data) < 24 or data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("invalid PNG header")
    if struct.unpack(">II", data[16:24]) != (item["width"], item["height"]):
        raise ValueError("PNG dimensions mismatch")

def load_manifest():
    m = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if m["version"] != 1 or m["source"]["repository"] != "techrote/entsta-maps":
        raise ValueError("unapproved source manifest")
    if not re.fullmatch(r"[0-9a-f]{40}", m["source"]["commit"]):
        raise ValueError("source must be a full commit SHA")
    ids = set()
    for item in m["assets"]:
        aid = item["id"]
        if not re.fullmatch(r"[a-z0-9_]+", aid) or aid in ids:
            raise ValueError("invalid or duplicate asset id")
        ids.add(aid)
        path = item["path"]
        if not path.startswith(("batches/", "experiments/")) or ".." in path.split("/") or not path.endswith(".png"):
            raise ValueError("unexpected source path")
        if item["local"] != f"assets/local/{aid}.png":
            raise ValueError("unexpected local target")
        if not re.fullmatch(r"[0-9a-f]{40}", item["git_blob"]):
            raise ValueError("invalid Git blob SHA")
        if not 0 < item["bytes"] <= 20_000_000 or min(item["width"], item["height"]) <= 0:
            raise ValueError("invalid asset size")
    return m

def main():
    m = load_manifest()
    base = "https://raw.githubusercontent.com/techrote/entsta-maps/" + m["source"]["commit"] + "/"
    for item in m["assets"]:
        out = ROOT / item["local"]
        if not out.resolve().is_relative_to((ROOT / "assets").resolve()):
            raise ValueError("local target escapes assets")
        if out.exists():
            try:
                verify(out.read_bytes(), item)
                print("VERIFIED", item["id"])
                continue
            except ValueError:
                pass
        url = base + urllib.parse.quote(item["path"], safe="/")
        req = urllib.request.Request(url, headers={"User-Agent": "WAKE13 asset intake"})
        with urllib.request.urlopen(req, timeout=60) as response:
            data = response.read(item["bytes"] + 1)
        verify(data, item)
        out.parent.mkdir(parents=True, exist_ok=True)
        tmp = out.with_suffix(".png.tmp")
        tmp.write_bytes(data)
        tmp.replace(out)
        print("HYDRATED", item["id"], item["git_blob"])

if __name__ == "__main__":
    main()
