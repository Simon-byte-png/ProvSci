"""Claims: turn mined candidates into tasks, evidence, and ResultCards.

声明：从抽取结果发现可转成任务的候选事实，并组装证据与 ResultCard。

Public surface maps to :mod:`provsci.models`, :mod:`provsci.contract`,
:mod:`provsci.schema`, and path helpers used when materializing claims.
"""

from __future__ import annotations

from ..contract import validate_sample_contract
from ..models import Candidate
from ..path import PathExecutionError, PathExecutor, extract_relation_claim
from ..schema import EvidenceSpan, PathStep, ResultCard

__all__ = [
    "Candidate",
    "EvidenceSpan",
    "PathExecutionError",
    "PathExecutor",
    "PathStep",
    "ResultCard",
    "extract_relation_claim",
    "validate_sample_contract",
]
