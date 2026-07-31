# Task Plot Review

## Final status

PASS after one initial generation and five targeted correction iterations (the fifth used the round-4 image as an edit target).

## Evidence match

- Task and construct labels match the canonical task folder and config.
- Four representative rows are present exactly once: Director Critical, Director Control, Rule Critical, Rule Control.
- Phase order matches `src/run_trial.py`: Study -> Listen -> Click object -> Click destination -> Fixation.
- Timings match the human config: 5.0 s study, 2.8 s instruction, one 5.0 s maximum pointer-sequence window, and 0.5 s fixation.
- The two click panels explicitly show one shared selection window; they do not imply two independent response windows.
- Each shelf is 4 x 4, contains exactly eight objects, and contains exactly five gray-backed cells.
- Critical rows contain three size-ordered blue balls. Control rows replace only the gray-cell smallest blue competitor with a purple diamond.
- The middle blue ball is selected and the empty cell one row below is the destination.
- Director rows show the director cue; Rule rows show `IGNORE GRAY CELLS`.
- Listen panels contain no response cursor; all Fixation panels contain `+`.

## Visual quality

- Final title, `Construct:` subtitle, and borderless TaskBeacon lockup are fully separated from timeline content.
- All row, phase, instruction, and timing text is legible at document preview scale.
- No label, stimulus, arrow, shelf, or logo overlaps another element.
- Object scale is consistent and every object remains inside one shelf cell.
- The diagram uses a functional scientific timeline layout with restrained condition colors.
- The raw pre-header image is preserved at `references/task_plot_timeline_raw.png`.

## Iteration record

1. Initial: rejected for seven-object shelves, too few gray cells, and ambiguous response-window labeling.
2. Correction 1: rejected because Critical/Control object semantics and counts were still wrong.
3. Correction 2: rejected because object positions did not match the canonical scene.
4. Correction 3: accepted shelf geometry and stimuli; rejected cursor in Listen and missing fixation crosses.
5. Correction 4: rejected because the requested small fix drifted the shelf scene.
6. Correction 5 (targeted edit of correction 3): passed; removed Listen cursors and filled all fixation crosses without stimulus drift.

## README embed

- `README.md` uses `![Task Flow](task_flow.png)` immediately under `## 2. Task Flow`.
