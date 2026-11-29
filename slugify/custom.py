"""Custom extension added in the fork Olcito/python-slugify (Olcayto Koruk)."""

from __future__ import annotations

from .slugify import slugify

__all__ = ['slugify_filename']


def slugify_filename(text: str, extension: str = '', max_length: int = 50) -> str:
    """
    Build a safe file name from any text.

    Example: slugify_filename('Raport koncowy 2026!', 'PDF') -> 'raport-koncowy-2026.pdf'

    :param text: any text, e.g. a document title
    :param extension: optional file extension, with or without a dot
    :param max_length: maximum length of the name part (cut on a word boundary)
    :return: slug + '.' + extension; 'file' is used if the text gives an empty slug
    """
    base = slugify(text, max_length=max_length, word_boundary=True) or 'file'
    ext = slugify(extension).replace('-', '') if extension else ''
    return f'{base}.{ext}' if ext else base
