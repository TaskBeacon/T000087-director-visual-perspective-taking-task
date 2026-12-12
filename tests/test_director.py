from pathlib import Path
from types import SimpleNamespace
import wave

import pytest
import yaml
from src.utils import resolve_trial_plan, summarize, context_order

ROOT = Path(__file__).parents[1]


def test_all_scenes_and_audio():
    config = yaml.safe_load((ROOT/"config/config.yaml").read_text(encoding="utf8"))
    settings = SimpleNamespace(**config["task"])
    assert len(settings.scene_specs) == 8
    for item, scene in settings.scene_specs.items():
        pair = [resolve_trial_plan(f"{status}_{item}", settings) for status in ("critical", "control")]
        assert pair[0].expected_sequence == pair[1].expected_sequence
        assert pair[0].competitor_id and not pair[1].competitor_id
        assert pair[0].objects[2]["cell"] in pair[0].occluded_cells
        target, other, competitor = pair[0].objects[:3]
        attr = "size" if item.endswith(("small", "large")) else "cell"
        sign = 1 if item.endswith(("small", "top")) else -1
        assert sign*competitor[attr] < sign*target[attr] < sign*other[attr]
        delta = {"down":4, "up":-4, "left":-1, "right":1}[scene["instruction"].split()[-1].rstrip(".")]
        assert scene["destination_cell"] == target["cell"] + delta
        with wave.open(str(ROOT/config["stimuli"][scene["audio_id"]]["file"])) as wav:
            assert wav.getnframes()/wav.getframerate() <= config["timing"]["instruction_duration"]
    settings.scene_specs["ball_small"]["occluded_cells"] = [1, 4, 5, 8, 9]
    with pytest.raises(ValueError):
        resolve_trial_plan("critical_ball_small", settings)


def test_context_order_and_practice():
    assert context_order(998, ["director","rule"]) == ["director","rule"]
    assert context_order(999, ["director","rule"]) == ["rule","director"]
    assert summarize([{"is_practice": True, "correct": True}, {"correct": False, "timed_out": True}])["accuracy"] == 0

def test_sampler_pointer_sequence():
    from responders.task_sampler import TaskSamplerResponder
    sampler = TaskSamplerResponder(error_rate=0, timeout_rate=0)
    for index in (0, 1):
        expected = ["ball_small_target", "slot_9"]
        obs = SimpleNamespace(valid_keys=expected, phase="pointer_sequence", trial_id=1,
                              task_factors={"selection_index": index, "expected_sequence": expected})
        assert sampler.act(obs).key == expected[index]
