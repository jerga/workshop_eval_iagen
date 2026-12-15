from __future__ import annotations

from eval.common.deepeval_model import build_deepeval_model
from deepeval.metrics import ToolCorrectnessMetric
from deepeval.test_case import ToolCallParams


def tool_correctness_metric(
    threshold: float,
    should_exact_match: bool = True,
    should_consider_ordering: bool = False,
) -> ToolCorrectnessMetric:
    """Construit la métrique Tool correctness pour valider les outils appeles."""
    model = build_deepeval_model()
    return ToolCorrectnessMetric(
        model=model,
        threshold=threshold,
        should_exact_match=should_exact_match,
        should_consider_ordering=should_consider_ordering,
        evaluation_params=[ToolCallParams.INPUT_PARAMETERS],
        async_mode=False,
    )
