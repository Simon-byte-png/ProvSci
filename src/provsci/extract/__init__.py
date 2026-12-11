"""Extract: mine numbers, units, tables, text spans, and figure points.

抽取：从页面抽出文字、表格、数值、单位和行列/图点位置。

Public surface maps to :mod:`provsci.miner`, :mod:`provsci.values`, and
:mod:`provsci.figures`.
"""

from __future__ import annotations

from ..figures import iter_figure_points, resolve_figure_point
from ..miner import (
    is_core_result_candidate,
    is_result_paragraph,
    mine_figure_numeric_candidates,
    mine_numeric_table_candidates,
    mine_numeric_text_candidates,
    mine_supplement_numeric_candidates,
    mine_text_relations,
)
from ..values import NumberUnit, parse_measurement, parse_number_unit

__all__ = [
    "NumberUnit",
    "is_core_result_candidate",
    "is_result_paragraph",
    "iter_figure_points",
    "mine_figure_numeric_candidates",
    "mine_numeric_table_candidates",
    "mine_numeric_text_candidates",
    "mine_supplement_numeric_candidates",
    "mine_text_relations",
    "parse_measurement",
    "parse_number_unit",
    "resolve_figure_point",
]
