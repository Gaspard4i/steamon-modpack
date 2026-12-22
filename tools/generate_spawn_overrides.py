"""Builds the datapack that removes every natural legendary/mythical/ultra beast/paradox spawn.

Usage: python generate_spawn_overrides.py <dir with mod jars> [more dirs] > steamon-spawns.zip
Run it again after updating Cobblemon, Mega Showdown, ATM x MSD or Myths and Legends.
"""
import glob
import io
import json
import re
import sys
import zipfile

BANNED = {"legendary", "mythical", "ultra_beast", "paradox"}


def key(name):
    return re.sub(r"[^a-z0-9]", "", name.split()[0].split(":")[-1].lower()) if name.strip() else ""


def names(spawn):
    herd = spawn.get("herdablePokemon", [])
    return [key(p) for p in [spawn.get("pokemon", "")] + [h.get("pokemon", "") for h in herd] if p]


jars = [j for d in sys.argv[1:] for j in sorted(glob.glob(d + "/*.jar") + glob.glob(d + "/*.zip"))
        if "steamon-spawns" not in j]
labels, pools = {}, {}
for jar in jars:
    with zipfile.ZipFile(jar) as z:
        for path in z.namelist():
            if not (path.startswith("data/") and path.endswith(".json")):
                continue
            if "/species/" not in path and "/spawn_pool_world/" not in path:
                continue
            try:
                data = json.loads(z.read(path))
            except ValueError:
                print(f"unreadable, skipped: {jar} {path}", file=sys.stderr)
                continue
            if "/species/" in path:
                if "name" in data:
                    labels.setdefault(key(data["name"]), set()).update(data.get("labels", []))
            else:
                pools.setdefault(path, []).append(data)

banned = {name for name, found in labels.items() if found & BANNED}
overrides, removed = {}, set()
for path, versions in pools.items():
    spawns = [s for v in versions for s in v.get("spawns", [])]
    bad = {n for s in spawns for n in names(s) if n in banned}
    if not bad:
        continue
    removed |= bad
    kept = [s for s in versions[-1].get("spawns", []) if not banned & set(names(s))]
    overrides[path] = dict(versions[-1], enabled=bool(kept), spawns=kept)

assert overrides, "no banned spawn found, wrong input directory?"
assert not any(banned & set(names(s)) for o in overrides.values() for s in o["spawns"])

out = io.BytesIO()
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    files = {"pack.mcmeta": {"pack": {"pack_format": 48, "description": "Steamon: no legendary spawns"}}}
    files.update(overrides)
    for path, data in sorted(files.items()):
        z.writestr(zipfile.ZipInfo(path, (2026, 1, 1, 0, 0, 0)), json.dumps(data), zipfile.ZIP_DEFLATED)
sys.stdout.buffer.write(out.getvalue())
print(f"{len(overrides)} spawn files overridden, {len(removed)} species removed", file=sys.stderr)
