"""Write MANIFEST.sha256 for a folder and optionally zip it. Offline, stdlib only."""
import argparse
import hashlib
import os
import sys
import zipfile


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--zip", dest="zip_path")
    args = ap.parse_args()
    root = os.path.abspath(args.folder)
    if not os.path.isdir(root):
        print(f"not a folder: {root}", file=sys.stderr)
        return 1

    files = []
    for dirpath, _, names in os.walk(root):
        for n in names:
            p = os.path.join(dirpath, n)
            rel = os.path.relpath(p, root).replace(os.sep, "/")
            if rel == "MANIFEST.sha256":
                continue
            files.append((rel, p))
    files.sort()
    with open(os.path.join(root, "MANIFEST.sha256"), "w", encoding="utf-8", newline="\n") as m:
        for rel, p in files:
            m.write(f"{sha256_file(p)} *{rel}\n")
    print(f"manifest: {len(files)} files")

    if args.zip_path:
        zp = os.path.abspath(args.zip_path)
        if os.path.commonpath([zp, root]) == root:
            print("zip must not be inside the phase folder", file=sys.stderr)
            return 1
        os.makedirs(os.path.dirname(zp), exist_ok=True)
        parent = os.path.dirname(root)
        with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED) as z:
            for rel, p in files + [("MANIFEST.sha256", os.path.join(root, "MANIFEST.sha256"))]:
                z.write(p, arcname=os.path.relpath(p, parent).replace(os.sep, "/"))
        print(f"zip: {zp}\nsha256: {sha256_file(zp)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
