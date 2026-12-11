"""Ingest: load papers and experiment files into a DocumentPackage.

导入：把 PDF/HTML/JSON/CSV/JATS 等输入规范化成带页码与 hash 的文档包。

Public surface maps to :mod:`provsci.adapters` (and optional layout adapters).
"""

from __future__ import annotations

from ..adapters import AdapterError, DocumentAdapter, load_document
from ..layout_adapters import DoclingAdapter, OptionalParserUnavailable
from ..models import DocumentPackage, InputError

__all__ = [
    "AdapterError",
    "DoclingAdapter",
    "DocumentAdapter",
    "DocumentPackage",
    "InputError",
    "OptionalParserUnavailable",
    "load_document",
]
