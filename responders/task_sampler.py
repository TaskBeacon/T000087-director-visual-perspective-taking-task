from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from psyflow.sim.contracts import Action, Feedback, Observation, SessionInfo


class ScriptedResponder:
    def start_session(self, session: SessionInfo, rng: Any) -> None:
        return None

    def on_feedback(self, feedback: Feedback) -> None:
        return None

    def end_session(self) -> None:
        return None

    def act(self, observation: Observation) -> Action:
        keys = [str(value) for value in observation.valid_keys]
        if not keys:
            return Action(key=None, rt_s=None)
        if observation.phase in {"instruction", "block_break", "good_bye"}:
            return Action(key="space", rt_s=0.05)
        if observation.phase in {"object_selection", "pointer_sequence"}:
            expected = [str(value) for value in observation.task_factors.get("expected_sequence", [])]
            index = int(observation.task_factors.get("selection_index", 0))
            if index < len(expected):
                return Action(key=expected[index], rt_s=0.18 + 0.12 * index)
        return Action(key=keys[0], rt_s=0.10)


@dataclass
class TaskSamplerResponder:
    error_rate: float = 0.18
    timeout_rate: float = 0.04
    first_click_rt_s: float = 0.45
    move_click_rt_s: float = 0.70

    def __post_init__(self) -> None:
        self._rng: Any = None
        self._trial_modes: dict[str, str] = {}

    def start_session(self, session: SessionInfo, rng: Any) -> None:
        self._rng = rng

    def on_feedback(self, feedback: Feedback) -> None:
        return None

    def end_session(self) -> None:
        self._rng = None
        self._trial_modes.clear()

    def act(self, observation: Observation) -> Action:
        keys = [str(value) for value in observation.valid_keys]
        if not keys:
            return Action(key=None, rt_s=None)
        if observation.phase not in {"object_selection", "pointer_sequence"}:
            return Action(key="space" if "space" in keys else keys[0], rt_s=0.10)

        trial_key = str(observation.trial_id)
        if trial_key not in self._trial_modes:
            roll = float(self._rng.random()) if self._rng is not None else 1.0
            if roll < self.timeout_rate:
                self._trial_modes[trial_key] = "timeout"
            elif roll < self.timeout_rate + self.error_rate:
                self._trial_modes[trial_key] = "error"
            else:
                self._trial_modes[trial_key] = "correct"

        mode = self._trial_modes[trial_key]
        if mode == "timeout":
            return Action(key=None, rt_s=None)
        expected = [str(value) for value in observation.task_factors.get("expected_sequence", [])]
        index = int(observation.task_factors.get("selection_index", 0))
        if index >= len(expected):
            return Action(key=None, rt_s=None)
        key = expected[index]
        if mode == "error" and index == 0:
            privileged = observation.task_factors.get("competitor_id")
            alternatives = [value for value in keys if value != key and not value.startswith("slot_")]
            key = str(privileged) if privileged in keys else (alternatives[0] if alternatives else key)
        rt = self.first_click_rt_s if index == 0 else self.move_click_rt_s
        return Action(key=key, rt_s=rt)
