#!/usr/bin/env python3
"""Move inlined images and large <head> CSS/JS of a knitted note into separate files.

Usage: python3 tools/externalize.py notes/NAME.html [...]

Images go to notes/NAME_files/, shared CSS/JS to notes/assets/ (named by content hash, so
notes built with the same libraries share one copy). Re-running on a converted page is a no-op.
"""
import base64, hashlib, re, sys
from pathlib import Path

MIN_LIB = 2000  # characters; smaller <style>/<script> blocks stay inline
EXT = {"png": "png", "jpeg": "jpg", "gif": "gif", "webp": "webp", "svg+xml": "svg"}
# Script first: jQuery contains "<style" inside strings, so each script must be consumed whole.
BLOCK = re.compile(r'<script>(?P<js>.*?)</script>|<style type="text/css">(?P<css>.*?)</style>', re.S)
IMG = re.compile(r'(?<=src=")data:image/([a-z+]+);base64,([A-Za-z0-9+/=]+)(?=")')


def convert(page):
    original = page.read_bytes().decode("utf-8")
    cut = original.index("</head>")
    files, restore = {}, {}

    def lib(m):
        kind = "js" if m["js"] is not None else "css"
        text = m[kind]
        if len(text) < MIN_LIB:
            return m[0]
        data = text.encode("utf-8")
        ref = f"assets/{hashlib.sha256(data).hexdigest()[:12]}.{kind}"
        files[ref] = data
        tag = f'<script src="{ref}"></script>' if kind == "js" else f'<link rel="stylesheet" href="{ref}">'
        restore[tag] = m[0]
        return tag

    n = 0

    def img(m):
        nonlocal n
        n += 1
        ref = f"{page.stem}_files/fig-{n:02d}.{EXT[m[1]]}"
        files[ref] = base64.b64decode(m[2], validate=True)
        restore[f'src="{ref}"'] = f'src="data:image/{m[1]};base64,{base64.b64encode(files[ref]).decode()}"'
        return ref

    result = BLOCK.sub(lib, original[:cut]) + IMG.sub(img, original[cut:])
    if not files:
        return print(f"{page}: nothing to do")

    # Putting every piece back must reproduce the input exactly; otherwise write nothing.
    back = result
    for new, old in restore.items():
        back = back.replace(new, old)
    if back != original:
        sys.exit(f"{page}: round-trip check failed, nothing written")

    for ref, data in files.items():
        out = page.parent / ref
        out.parent.mkdir(exist_ok=True)
        out.write_bytes(data)
    page.write_bytes(result.encode("utf-8"))
    print(f"{page}: {len(original.encode('utf-8'))} -> {len(result.encode('utf-8'))} bytes, {n} images")


for arg in sys.argv[1:]:
    convert(Path(arg))
