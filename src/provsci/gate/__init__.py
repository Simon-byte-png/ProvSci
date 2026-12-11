"""Gate: enrich quality signals and route Gold / Silver / human review.

门禁：按验证结果、许可与语义质量把样本分成 gold / silver / raw（人工复核）。

Public surface maps to :mod:`provsci.classify` and curation helpers in
:mod:`provsci.verifier`.
"""

from __future__ import annotations

from ..classify import enrich_sample
from ..profile import resolve_domain
from ..verifier import curate_bucket, is_known_license

__all__ = [
    "curate_bucket",
    "enrich_sample",
    "is_known_license",
    "resolve_domain",
]
