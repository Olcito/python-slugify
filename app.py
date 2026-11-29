"""Test application for the customized python-slugify fork (editable install)."""

import slugify as slugify_pkg
from slugify import slugify, slugify_filename

print("python-slugify version :", slugify_pkg.__version__)
print("Loaded from            :", slugify_pkg.__file__)
print()

print("--- Original function: slugify() ---")
print(slugify("Wrocław Zoo – Bilet Fiyatları 2026!"))
print()

print("--- Custom function: slugify_filename() ---")
examples = [
    ("Wrocław Zoo – Bilet Fiyatları 2026!", "pdf"),
    ("Raport końcowy: Projekt Open Source", ".DOCX"),
    ("Lab Report - Security Audit of an Open Source Library (final version)", "md"),
    ("!!!", "txt"),
    ("Notes without extension", ""),
]
for text, ext in examples:
    print(f"{text!r:75} ext={ext!r:8} -> {slugify_filename(text, ext)}")
