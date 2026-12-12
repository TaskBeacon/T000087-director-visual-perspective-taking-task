from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Any

from psychopy import visual


CELL_POSITIONS = tuple(
    (x, y)
    for y in (4.2, 1.4, -1.4, -4.2)
    for x in (-4.5, -1.5, 1.5, 4.5)
)


@dataclass(frozen=True)
class TrialPlan:
    condition_id: str
    item_id: str
    competitor_status: str
    instruction: str
    audio_id: str
    target_id: str
    competitor_id: str | None
    destination_id: str
    occluded_cells: tuple[int, ...]
    objects: tuple[dict[str, Any], ...]

    @property
    def expected_sequence(self) -> list[str]:
        return [self.target_id, self.destination_id]

    def factors(self, context: str) -> dict[str, Any]:
        return {
            "context": context,
            "item_id": self.item_id,
            "competitor_status": self.competitor_status,
            "target_id": self.target_id,
            "competitor_id": self.competitor_id,
            "destination_id": self.destination_id,
            "expected_sequence": self.expected_sequence,
        }


@dataclass
class SceneBundle:
    stimuli: list[Any]
    targets: dict[str, Any]


def resolve_trial_plan(condition: str, settings: Any) -> TrialPlan:
    label = str(condition)
    status, separator, item_id = label.partition("_")
    if separator != "_" or status not in {"critical", "control"}:
        raise ValueError(f"Unsupported Director Task condition: {label}")
    specs = dict(settings.scene_specs)
    if item_id not in specs:
        raise KeyError(f"Missing scene_specs entry for {item_id}")
    scene = dict(specs[item_id])
    privileged = dict(scene["competitor"])
    private_object = privileged if status == "critical" else dict(scene["control"])
    objects = (
        dict(scene["target"]),
        dict(scene["comparison"]),
        private_object,
        *(dict(value) for value in scene["fillers"]),
    )
    if len(objects) != 8:
        raise ValueError(f"Scene {item_id} must contain exactly eight objects")
    occupied = [int(obj["cell"]) for obj in objects]
    if len(set(occupied)) != 8:
        raise ValueError(f"Scene {item_id} contains overlapping object cells")
    hidden = set(scene["occluded_cells"])
    if (len(hidden) != 5 or occupied[2] not in hidden
            or any(cell in hidden for cell in occupied[:2])
            or scene["competitor"]["cell"] != scene["control"]["cell"]):
        raise ValueError(f"Invalid shared or hidden referent in {item_id}")
    destination_cell = int(scene["destination_cell"])
    if destination_cell in occupied or destination_cell in hidden:
        raise ValueError(f"Scene {item_id} destination cell must be empty")
    return TrialPlan(
        condition_id=label,
        item_id=item_id,
        competitor_status=status,
        instruction=str(scene["instruction"]),
        audio_id=str(scene["audio_id"]),
        target_id=str(scene["target"]["id"]),
        competitor_id=str(privileged["id"]) if status == "critical" else None,
        destination_id=f"slot_{destination_cell}",
        occluded_cells=tuple(int(value) for value in scene["occluded_cells"]),
        objects=tuple(objects),
    )


def context_order(subject_id: object, configured: list[str]) -> list[str]:
    order = [str(value) for value in configured]
    if len(order) != 2:
        return order
    digits = "".join(c for c in str(subject_id) if c.isdigit())
    return order if int(digits or 0) % 2 == 0 else list(reversed(order))


def _star_vertices(radius: float) -> list[tuple[float, float]]:
    points: list[tuple[float, float]] = []
    for index in range(10):
        angle = math.pi / 2 + index * math.pi / 5
        current = radius if index % 2 == 0 else radius * 0.45
        points.append((current * math.cos(angle), current * math.sin(angle)))
    return points


def _object_stim(win, spec: dict[str, Any]):
    pos = CELL_POSITIONS[int(spec["cell"])]
    size = float(spec["size"])
    color = str(spec["color"])
    kind = str(spec["kind"])
    common = {"win": win, "pos": pos, "fillColor": color, "lineColor": "#111827", "lineWidth": 1.5}
    if kind == "circle":
        return visual.Circle(radius=size / 2, **common)
    if kind == "rect":
        return visual.Rect(width=size, height=size, **common)
    if kind == "triangle":
        return visual.Polygon(edges=3, radius=size / 1.65, ori=0, **common)
    if kind == "diamond":
        return visual.Polygon(edges=4, radius=size / 1.45, ori=45, **common)
    if kind == "star":
        return visual.ShapeStim(vertices=_star_vertices(size / 2), closeShape=True, **common)
    raise ValueError(f"Unsupported object kind: {kind}")


def build_scene(
    win,
    stim_bank,
    plan: TrialPlan,
    context: str,
    *,
    instruction_visible: bool = False,
    listening_visible: bool = False,
) -> SceneBundle:
    cells: dict[str, Any] = {}
    stimuli: list[Any] = []
    for index, pos in enumerate(CELL_POSITIONS):
        cell = visual.Rect(
            win=win,
            width=2.7,
            height=2.5,
            pos=pos,
            fillColor="#9CA3AF" if index in plan.occluded_cells else "#F9FAFB",
            lineColor="#111827",
            lineWidth=2.0,
        )
        cells[f"slot_{index}"] = cell
        stimuli.append(cell)

    if context == "director":
        stimuli.extend(
            [
                visual.Rect(win=win, width=2.3, height=3.4, pos=(8.0, 0.0), fillColor="#93C5FD", lineColor="#1E3A8A", lineWidth=2),
                visual.Circle(win=win, radius=0.82, pos=(8.0, 1.7), fillColor="#F5D0A9", lineColor="#1F2937", lineWidth=2),
                visual.Circle(win=win, radius=0.08, pos=(7.72, 1.83), fillColor="#111827", lineColor="#111827"),
                visual.Circle(win=win, radius=0.08, pos=(8.28, 1.83), fillColor="#111827", lineColor="#111827"),
                stim_bank.get("director_caption"),
            ]
        )
    elif context == "rule":
        stimuli.extend(
            [
                visual.Rect(win=win, width=3.0, height=3.0, pos=(8.0, 0.0), fillColor="#E5E7EB", lineColor="#374151", lineWidth=2),
                stim_bank.get("rule_caption"),
            ]
        )
    else:
        raise ValueError(f"Unsupported context: {context}")

    object_targets: dict[str, Any] = {}
    for spec in plan.objects:
        obj = _object_stim(win, spec)
        object_targets[str(spec["id"])] = obj
        stimuli.append(obj)

    if instruction_visible:
        stimuli.append(stim_bank.get_and_format("instruction_line", instruction=plan.instruction))
    elif listening_visible:
        stimuli.append(stim_bank.get("listening_indicator"))

    return SceneBundle(stimuli=stimuli, targets={**object_targets, **cells})


def summarize(rows: list[dict[str, Any]]) -> dict[str, Any]:
    scored = [row for row in rows if not bool(row.get("is_practice"))]
    correct = [row for row in scored if bool(row.get("correct"))]
    critical = [row for row in scored if row.get("competitor_status") == "critical"]

    def accuracy(context: str, status: str | None = None) -> float:
        subset = [row for row in scored if row.get("context") == context]
        if status is not None:
            subset = [row for row in subset if row.get("competitor_status") == status]
        return sum(bool(row.get("correct")) for row in subset) / len(subset) if subset else 0.0

    return {
        "accuracy": len(correct) / len(scored) if scored else 0.0,
        "director_critical_accuracy": accuracy("director", "critical"),
        "rule_critical_accuracy": accuracy("rule", "critical"),
        "privileged_errors": sum(bool(row.get("privileged_error")) for row in critical),
        "timeouts": sum(bool(row.get("timed_out")) for row in scored),
    }
