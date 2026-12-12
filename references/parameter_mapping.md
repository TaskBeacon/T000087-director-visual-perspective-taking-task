# Parameter Mapping

## Mapping Table

| Parameter ID | Config Path | Implemented Value | Source Paper ID | Evidence (quote/figure/table) | Decision Type | Notes |
|---|---|---|---|---|---|---|
| grid_size | task.scene_specs + `src/utils.py:CELL_POSITIONS` | 4 x 4 | W2114366548; W2153515476 | Keysar Experiment 1, Fig. 1 and p. 33; Apperly General Method, p. 1205 | direct | Sixteen equally sized shelf cells. |
| occluded_slots | task.scene_specs.*.occluded_cells | 5 per scene | W2153515476 | General Method reports five occluded of sixteen slots, p. 1205 | direct | Patterns vary by item family. |
| objects_per_grid | task.scene_specs | 8 | W2153515476; W2100390828 | Apperly General Method, p. 1205; Dumontheil abstract/method summary | direct | Three relational objects plus five fillers. |
| context_factor | task.context_order | director / rule | W2153515476 | Experiment 3 compares ToM-use with a no-director dark-slot rule, pp. 1211-1212 | direct | Presented as counterbalanced within-session blocks. |
| competitor_factor | task.conditions | critical / control | W2114366548; W2153515476 | Matched control replaces the occluded potential referent with an unrelated object, Keysar p. 34 and Apperly p. 1206 | direct | Eight item families per level. |
| relational_instructions | task.scene_specs.*.instruction | size or vertical-position adjective + noun + one-slot move | W2114366548; W2153515476 | Keysar materials, p. 34; Apperly relational instruction template, pp. 1205 and 1212 | direct | Direction varies across items. |
| grid_study_duration | timing.grid_study_duration | 5.0 s | W2153515476 | Each new grid had 5,000 ms study time, p. 1206 | direct | Applies before every instruction. |
| instruction_duration | timing.instruction_duration | 3.6 s | W2153515476 | Prerecorded sound instructions; noun offsets averaged about 1.0-1.4 s, pp. 1206 and 1212 | adapted | Measured sentences last 3.049 to 3.404 s. The adapted ceiling protects the last word of every cue. |
| selection_timeout | timing.selection_timeout | 5.0 s | W2153515476 | Instructions were spaced at 5,000-ms intervals, p. 1206 | adapted | Full post-instruction pointer window. |
| response_mode | task.response_mode | ordered pointer sequence | W2153515476 | Participants clicked the object and moved the cursor to the destination slot, p. 1205 | direct | Click object, then click destination. |
| block_order | task.context_order | subject-parity counterbalanced | W2153515476; W2100390828 | Social and nonsocial perspective filters are matched factors | adapted | Avoids a fixed context-order effect. |
| trials_per_context | task.trials_per_context | 16 | W2114366548; W2153515476 | Papers used 12 arrays or 16 experimental plus 16 control grids | adapted | Eight matched critical/control pairs balance fidelity and run length. |
| feedback_duration | timing.feedback_duration | 0.75 s practice only | W2153515476 | No scored-trial correctness feedback reported | inferred | Practice feedback teaches the two-click response; scored trials have none. |
| iti_duration | timing.iti_duration | 0.5 s | W2153515476 | Exact post-selection interval not specified | inferred | Conservative separation between discrete task trials. |
| critical_outcome | output privileged_error | selected hidden same-category competitor | W2114366548 | Egocentric errors are selections of the occluded relational referent, pp. 34-35 | direct | Logged separately from other errors. |
