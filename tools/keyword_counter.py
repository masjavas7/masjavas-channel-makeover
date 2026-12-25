#!/usr/bin/env python3
"""Hitung karakter keyword channel (maks 500) / deskripsi channel (maks 1000).

Pakai: python3 tools/keyword_counter.py keyword "frasa satu, frasa dua"
       python3 tools/keyword_counter.py deskripsi-file.txt
"""
import sys

if sys.argv[1] == "keyword":
    text, limit = sys.argv[2], 500
else:
    text, limit = open(sys.argv[1], encoding="utf-8").read(), 1000
print(f"{len(text)}/{limit} karakter", "OK" if len(text) <= limit else "KELEBIHAN")
