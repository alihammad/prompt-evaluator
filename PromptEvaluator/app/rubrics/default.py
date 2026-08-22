from app.models.evaluation import DimensionName, TaskType

DEFAULT_WEIGHTS: dict[DimensionName, float] = {
    DimensionName.task_clarity: 0.20,
    DimensionName.context: 0.15,
    DimensionName.specificity: 0.15,
    DimensionName.goal_intent: 0.15,
    DimensionName.constraints: 0.10,
    DimensionName.output_specification: 0.15,
    DimensionName.examples: 0.05,
    DimensionName.robustness: 0.05,
}

# Overrides are deliberately configuration, rather than evaluator code. They may evolve independently.
TASK_WEIGHTS: dict[TaskType, dict[DimensionName, float]] = {
    TaskType.coding: {**DEFAULT_WEIGHTS, DimensionName.context: 0.20, DimensionName.constraints: 0.15,
                      DimensionName.examples: 0.0, DimensionName.specificity: 0.10},
    TaskType.analysis: {**DEFAULT_WEIGHTS, DimensionName.context: 0.20, DimensionName.constraints: 0.15,
                        DimensionName.examples: 0.0, DimensionName.specificity: 0.10},
    TaskType.agentic_task: {**DEFAULT_WEIGHTS, DimensionName.robustness: 0.15,
                             DimensionName.constraints: 0.15, DimensionName.examples: 0.0,
                             DimensionName.context: 0.10, DimensionName.output_specification: 0.10},
    TaskType.transformation: {**DEFAULT_WEIGHTS, DimensionName.examples: 0.0,
                              DimensionName.task_clarity: 0.25, DimensionName.goal_intent: 0.20,
                              DimensionName.context: 0.10},
}

GRADES = ((9.0, "Excellent"), (8.0, "Very Good"), (6.5, "Good"), (5.0, "Needs Improvement"), (0.0, "Poor"))

RUBRICS: dict[DimensionName, str] = {
    DimensionName.task_clarity: "0-2 indeterminate; 3-4 inferred with major ambiguity; 5-6 understandable with assumptions; 7-8 clear with minor ambiguity; 9-10 exceptionally clear and actionable.",
    DimensionName.context: "Score supplied background, inputs, audience, domain and prior state only when useful to the task. Mark irrelevant context as not relevant.",
    DimensionName.specificity: "Score concrete scope, details, success criteria and requested coverage appropriate to the task.",
    DimensionName.goal_intent: "Score how explicitly the desired outcome and purpose are stated.",
    DimensionName.constraints: "Score relevant limits, boundaries, tools, style, timing and exclusions; do not punish absent unnecessary constraints.",
    DimensionName.output_specification: "Score useful definition of format, structure, length and audience for the requested result.",
    DimensionName.examples: "Score relevant examples, references or edge cases. A simple task can be high and not require examples.",
    DimensionName.robustness: "Score resistance to ambiguity, conflict, missing inputs and unsafe assumptions; weight it most for multi-step/agentic work.",
}


def weights_for(task_type: TaskType) -> dict[DimensionName, float]:
    return TASK_WEIGHTS.get(task_type, DEFAULT_WEIGHTS).copy()
