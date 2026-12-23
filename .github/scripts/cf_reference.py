"""Point the CurseForge build at files CurseForge already hosts byte for byte.

CurseForge rejects such files when they sit in overrides/. Run from client/,
right before the final export. A version change must update this table.
"""
import json
import pathlib
import sys
import zipfile

# pack filename: (project id, file id, sha1)
HOSTED = {
    "cc-tweaked-1.21.1-forge-1.122.0.jar": (1247497, 10508341, "19fcf36b45d5927c8e5785bbf08c8a58fac4ee6a"),
    "ATM x MSD [v5.0].jar": (1815873, 9694596, "2754d532220f03fddafa07fef6888a938b0ead65"),
    "badgeit-neoforge-1.21.1-1.0.1.jar": (1706107, 9360037, "4f1ec7842933d6c502c12a09b1933b3a29d839fe"),
    "denseores-1.2.2.jar": (729297, 5831552, "2d9671b0c40eb4258cce6e2cd3a9f373df2352d6"),
    "neoorigins-2.2.40+1.21.1.jar": (1495375, 9678013, "e80c333c9e0de3ac801d46a9e0563479e389470d"),
    "TMTCF-NF-1.21.1-2.0.4.jar": (930346, 8665648, "5e0a33b5af457a23e0332169f7fd46aa538a4549"),
    "Bliss_v2.1.2_(Chocapic13_Shaders_edit).zip": (610844, 7251787, "ded6c8a98305f8aff90ef781e7585b33b8452cfd"),
    "ComplementaryReimagined_r5.9.3.zip": (627557, 8884654, "838139b54cddb56b2e83cd260d8efd960ac536d6"),
    "photon_v1.3b.zip": (1312687, 7927503, "d975d25c9686de5f10e8b86c8518613cdf3f040a"),
}


def check(zip_path):
    """Fail the build rather than upload a zip CurseForge will reject."""
    with zipfile.ZipFile(zip_path) as z:
        ids = [f["projectID"] for f in json.loads(z.read("manifest.json"))["files"]]
        embedded = [n for n in z.namelist() if n.rsplit("/", 1)[-1] in HOSTED]
    duplicates = sorted({i for i in ids if ids.count(i) > 1})
    absent = [p for p, _, _ in HOSTED.values() if p not in ids]
    if duplicates or embedded or absent:
        sys.exit(f"cf_reference.py: duplicates={duplicates} embedded={embedded} absent={absent}")
    print(f"checked {zip_path}: {len(ids)} references, no duplicate, nothing hosted is embedded")


def main(root=pathlib.Path(".")):
    missing = dict(HOSTED)
    for toml in sorted(root.glob("*/*.pw.toml")):
        if not toml.exists():  # removed above as a duplicate
            continue
        lines = toml.read_text(encoding="utf-8").splitlines()
        values = dict(l.split(" = ", 1) for l in lines if " = " in l)
        filename = values.get("filename", "").strip('"')
        if filename not in missing:
            continue
        project, file_id, sha1 = missing.pop(filename)
        # "packwiz curseforge detect" may already track this project under its
        # CurseForge slug: CF rejects a manifest listing a file twice.
        for other in root.glob("*/*.pw.toml"):
            if other != toml and {f"project-id = {project}", f'filename = "{filename}"'} & set(other.read_text(encoding="utf-8").splitlines()):
                other.unlink()
                print(f"removed duplicate reference {other}")
        toml.write_text(
            f'name = {values["name"]}\nfilename = "{filename}"\nside = {values.get("side", chr(34) + "both" + chr(34))}\n\n'
            f'[download]\nhash-format = "sha1"\nhash = "{sha1}"\nmode = "metadata:curseforge"\n\n'
            f"[update]\n[update.curseforge]\nfile-id = {file_id}\nproject-id = {project}\n",
            encoding="utf-8",
        )
        print(f"referenced {filename} -> {project}/{file_id}")
    if missing:
        sys.exit("cf_reference.py: not in the pack any more, update the table: " + ", ".join(missing))


if __name__ == "__main__":
    check(sys.argv[1]) if len(sys.argv) > 1 else main()
