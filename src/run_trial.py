from __future__ import annotations

from functools import partial
from typing import Any

from psyflow import StimUnit, next_trial_id, set_trial_context

from .utils import TrialPlan, build_scene, resolve_trial_plan


def _set_context(
    unit: StimUnit,
    *,
    trial_id: int,
    block_id: str,
    plan: TrialPlan,
    context: str,
    phase: str,
    deadline: float,
    valid_keys: list[str],
    stim_id: str,
    extras: dict[str, Any] | None = None,
) -> None:
    set_trial_context(
        unit,
        trial_id=trial_id,
        phase=phase,
        deadline_s=deadline,
        valid_keys=valid_keys,
        block_id=block_id,
        condition_id=plan.condition_id,
        task_factors={**plan.factors(context), **(extras or {})},
        stim_id=stim_id,
    )


def run_trial(
    win,
    kb,
    settings,
    condition,
    stim_bank,
    trigger_runtime,
    block_id=None,
    block_idx=None,
    is_practice=False,
):
    plan = resolve_trial_plan(str(condition), settings)
    context = str(block_id or "director")
    if context.startswith("practice_"):
        context = context.removeprefix("practice_")
    trial_id = next_trial_id()
    block_name = str(block_id or context)
    timing = {
        "study": float(settings.grid_study_duration),
        "instruction": float(settings.instruction_duration),
        "selection": float(settings.selection_timeout),
        "feedback": float(settings.feedback_duration),
        "iti": float(settings.iti_duration),
    }
    make_unit = partial(StimUnit, win=win, kb=kb, runtime=trigger_runtime)
    data: dict[str, Any] = {
        "trial_id": trial_id,
        "subject_id": settings.subject_id,
        "run_mode": settings.run_mode,
        "phase": "object_selection",
        "block_id": block_name,
        "block_idx": int(block_idx or 0),
        "condition": plan.condition_id,
        "condition_id": plan.condition_id,
        "context": context,
        "item_id": plan.item_id,
        "competitor_status": plan.competitor_status,
        "target_id": plan.target_id,
        "competitor_id": plan.competitor_id or "",
        "destination_id": plan.destination_id,
        "expected_sequence": list(plan.expected_sequence),
        "is_practice": bool(is_practice),
    }

    study_scene = build_scene(win, stim_bank, plan, context)
    study = make_unit(unit_label="grid_study").add_stim(study_scene.stimuli)
    _set_context(
        study,
        trial_id=trial_id,
        block_id=block_name,
        plan=plan,
        context=context,
        phase="grid_study",
        deadline=timing["study"],
        valid_keys=[],
        stim_id=f"{plan.condition_id}_{context}_study",
    )
    study.show(
        duration=timing["study"],
        onset_trigger=settings.triggers.get(f"study_{context}"),
    ).to_dict(data)

    audio_scene = build_scene(win, stim_bank, plan, context, listening_visible=bool(settings.voice_enabled))
    instruction_stimuli = list(audio_scene.stimuli)
    if bool(settings.voice_enabled):
        instruction_stimuli.append(stim_bank.get(plan.audio_id))
    else:
        instruction_stimuli.append(
            stim_bank.get_and_format("instruction_line", instruction=plan.instruction)
        )
    instruction = make_unit(unit_label="spoken_instruction").add_stim(
        instruction_stimuli
    )
    instruction_trigger = settings.triggers.get(
        f"instruction_{context}_{plan.competitor_status}"
    )
    _set_context(
        instruction,
        trial_id=trial_id,
        block_id=block_name,
        plan=plan,
        context=context,
        phase="spoken_instruction",
        deadline=timing["instruction"],
        valid_keys=[],
        stim_id=plan.audio_id,
    )
    instruction.show(
        duration=timing["instruction"],
        onset_trigger=instruction_trigger,
    ).to_dict(data)

    response_scene = build_scene(win, stim_bank, plan, context, instruction_visible=True)
    valid_targets = list(response_scene.targets)
    selection = make_unit(unit_label="pointer_sequence").add_stim(response_scene.stimuli)
    _set_context(
        selection,
        trial_id=trial_id,
        block_id=block_name,
        plan=plan,
        context=context,
        phase="object_selection",
        deadline=timing["selection"],
        valid_keys=valid_targets,
        stim_id=f"{plan.condition_id}_{context}_selection",
    )
    selection.capture_pointer_sequence(
        targets=response_scene.targets,
        max_selections=2,
        duration=timing["selection"],
        onset_trigger=settings.triggers.get("selection_onset"),
        selection_trigger=settings.triggers.get("pointer_select"),
        complete_trigger=settings.triggers.get("selection_complete"),
        timeout_trigger=settings.triggers.get("selection_timeout"),
    ).to_dict(data)

    responses = [str(value) for value in selection.get_state("responses", []) or []]
    completed = bool(selection.get_state("completed", False))
    object_id = responses[0] if responses else ""
    destination_id = responses[1] if len(responses) > 1 else ""
    object_correct = object_id == plan.target_id
    destination_correct = destination_id == plan.destination_id
    correct = completed and object_correct and destination_correct
    privileged_error = bool(
        plan.competitor_id and object_id == plan.competitor_id
    )
    data.update(
        selected_sequence=responses,
        selected_object_id=object_id,
        selected_destination_id=destination_id,
        response_times=list(selection.get_state("response_times", []) or []),
        object_selection_rt=selection.get_state("first_rt", None),
        completion_rt=selection.get_state("rt", None) if completed else None,
        object_correct=object_correct,
        destination_correct=destination_correct,
        privileged_error=privileged_error,
        timed_out=not completed,
        correct=correct,
        outcome="correct" if correct else ("timeout" if not completed else "incorrect"),
    )

    if is_practice:
        feedback_id = "feedback_correct" if correct else "feedback_incorrect"
        feedback = make_unit(unit_label="practice_feedback").add_stim(
            *build_scene(win, stim_bank, plan, context).stimuli,
            stim_bank.get(feedback_id),
        )
        _set_context(
            feedback,
            trial_id=trial_id,
            block_id=block_name,
            plan=plan,
            context=context,
            phase="practice_feedback",
            deadline=timing["feedback"],
            valid_keys=[],
            stim_id=feedback_id,
            extras={"correct": correct},
        )
        feedback.show(
            duration=timing["feedback"],
            onset_trigger=settings.triggers.get(feedback_id),
        ).to_dict(data)

    iti = make_unit(unit_label="iti").add_stim(stim_bank.get("fixation"))
    _set_context(
        iti,
        trial_id=trial_id,
        block_id=block_name,
        plan=plan,
        context=context,
        phase="iti",
        deadline=timing["iti"],
        valid_keys=[],
        stim_id="fixation",
    )
    iti.show(
        duration=timing["iti"],
        onset_trigger=settings.triggers.get("iti"),
    ).to_dict(data)
    return data
