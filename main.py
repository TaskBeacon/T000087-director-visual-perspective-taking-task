from __future__ import annotations

from contextlib import nullcontext
from functools import partial
from pathlib import Path

import pandas as pd
from psychopy import core
from psyflow import (
    BlockUnit,
    StimBank,
    StimUnit,
    SubInfo,
    TaskSettings,
    context_from_config,
    initialize_exp,
    initialize_triggers,
    load_config,
    parse_task_run_options,
    runtime_context,
)

from src.run_trial import run_trial
from src.utils import context_order, summarize


MODES = ("human", "qa", "sim")
DEFAULT_CONFIG_BY_MODE = {
    "human": "config/config.yaml",
    "qa": "config/config_qa.yaml",
    "sim": "config/config_scripted_sim.yaml",
}


def run(options):
    root = Path(__file__).resolve().parent
    config = load_config(str(options.config_path))
    output_dir, scope, context = None, nullcontext(), None
    if options.mode in ("qa", "sim"):
        context = context_from_config(task_dir=root, config=config, mode=options.mode)
        output_dir, scope = context.output_dir, runtime_context(context)

    with scope:
        if options.mode == "qa":
            subject = {"subject_id": "qa"}
        elif options.mode == "sim":
            subject = {"subject_id": str(context.session.participant_id or "sim087")}
        else:
            subject = SubInfo(config["subform_config"]).collect()

        settings = TaskSettings.from_dict(config["task_config"])
        settings.add_subinfo(subject)
        settings.run_mode = options.mode
        # Preserve within-participant reproducibility across Python and browser runtimes.
        suffix = "".join(c for c in str(subject["subject_id"]) if c.isdigit())
        settings.set_block_seed(int(config["task_config"]["overall_seed"]) + int(suffix or 0))
        if output_dir is not None:
            settings.save_path = str(output_dir)
            output_dir.mkdir(parents=True, exist_ok=True)
            settings.res_file = str(output_dir / f"{options.mode}_trace.csv")
            settings.log_file = str(output_dir / f"{options.mode}_psychopy.log")
            settings.json_file = str(output_dir / f"{options.mode}_settings.json")

        settings.triggers = config["trigger_config"]
        triggers = (
            initialize_triggers(mock=True)
            if options.mode in ("qa", "sim")
            else initialize_triggers(config)
        )
        win, kb = initialize_exp(settings)
        bank = StimBank(win, config["stim_config"]).preload_all()
        settings.save_to_json()
        triggers.send(settings.triggers.get("experiment_start"))

        StimUnit("instruction", win, kb, runtime=triggers).add_stim(
            bank.get("instruction_general")
        ).wait_and_continue()

        rows: list[dict] = []
        practice = (
            BlockUnit(
                block_id="practice_director",
                block_idx=0,
                settings=settings,
                window=win,
                keyboard=kb,
                n_trials=len(settings.practice_conditions),
                seed=int(settings.block_seed[0]),
            )
            .generate_conditions(
                condition_labels=list(settings.practice_conditions),
                order="sequential",
            )
            .run_trial(
                partial(
                    run_trial,
                    stim_bank=bank,
                    trigger_runtime=triggers,
                    block_id="practice_director",
                    block_idx=0,
                    is_practice=True,
                )
            )
        )
        practice.to_dict(rows)

        order = context_order(subject["subject_id"], list(settings.context_order))
        weights = settings.resolve_condition_weights()
        for block_index, block_name in enumerate(order):
            StimUnit(f"{block_name}_instruction", win, kb, runtime=triggers).add_stim(
                bank.get(f"{block_name}_block_instruction")
            ).wait_and_continue()

            block = (
                BlockUnit(
                    block_id=block_name,
                    block_idx=block_index,
                    settings=settings,
                    window=win,
                    keyboard=kb,
                    n_trials=int(settings.trials_per_context),
                    seed=int(settings.block_seed[block_index]),
                )
                .generate_conditions(
                    n_trials=int(settings.trials_per_context),
                    condition_labels=list(settings.conditions),
                    weights=weights,
                    order="random",
                )
                .on_start(lambda _, runtime=triggers: runtime.send(settings.triggers.get("block_start")))
                .on_end(lambda _, runtime=triggers: runtime.send(settings.triggers.get("block_end")))
                .run_trial(
                    partial(
                        run_trial,
                        stim_bank=bank,
                        trigger_runtime=triggers,
                        block_id=block_name,
                        block_idx=block_index,
                        is_practice=False,
                    )
                )
            )
            block_rows: list[dict] = []
            block.to_dict(block_rows)
            rows.extend(block_rows)

            if block_index < len(order) - 1:
                scored = [row for row in block_rows if not row.get("is_practice")]
                accuracy = sum(bool(row.get("correct")) for row in scored) / len(scored) if scored else 0.0
                privileged_errors = sum(bool(row.get("privileged_error")) for row in scored)
                StimUnit("block_break", win, kb, runtime=triggers).add_stim(
                    bank.get_and_format(
                        "block_break",
                        accuracy=accuracy,
                        privileged_errors=privileged_errors,
                    )
                ).wait_and_continue()

        summary = summarize(rows)
        StimUnit("good_bye", win, kb, runtime=triggers).add_stim(
            bank.get_and_format("good_bye", **summary)
        ).wait_and_continue(terminate=True)

        triggers.send(settings.triggers.get("experiment_end"))
        pd.DataFrame(rows).to_csv(settings.res_file, index=False)
        triggers.close()
        core.quit()


def main():
    run(
        parse_task_run_options(
            task_root=Path(__file__).resolve().parent,
            description="Run the Director Visual Perspective-Taking Task",
            default_config_by_mode=DEFAULT_CONFIG_BY_MODE,
            modes=MODES,
        )
    )


if __name__ == "__main__":
    main()
