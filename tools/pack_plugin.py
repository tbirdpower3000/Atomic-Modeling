#!/usr/bin/env python3
"""Zip classroom/plugin/ into classroom/atomic-modeling-classroom.zip for upload in the Claude app.
   python tools/pack_plugin.py      Re-run after changing anything in classroom/plugin/."""
import os, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "classroom", "plugin")
OUT = os.path.join(ROOT, "classroom", "atomic-modeling-classroom.zip")

with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
    for d, _, files in sorted(os.walk(SRC)):
        for f in sorted(files):
            if f == ".DS_Store":
                continue
            p = os.path.join(d, f)
            info = zipfile.ZipInfo(os.path.relpath(p, SRC), date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            z.writestr(info, open(p, "rb").read())
print("wrote", os.path.relpath(OUT, ROOT))
