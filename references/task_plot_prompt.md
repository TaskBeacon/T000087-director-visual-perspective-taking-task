Use case: infographic-diagram
Asset type: TaskBeacon task flow diagram
Primary request: Create a clean, publication-ready task flow diagram as a timeline collection for the behavioral task described below.

Task: Director Visual Perspective-Taking Task
Construct: visual perspective taking / referential communication
Rows/conditions:
- Director Critical: a director stands behind a 4 x 4 shelf; a smaller blue ball is hidden in a gray-backed cell and the mutually visible middle-sized blue ball is the correct referent.
- Director Control: same director and correct referent, but the hidden smaller blue competitor is replaced by an unrelated purple diamond.
- Rule Critical: no director; the same critical shelf appears and the rule is to ignore gray-backed cells.
- Rule Control: no director; the same control shelf appears and the rule is to ignore gray-backed cells.

Timeline phases:
- Director Critical: Study shelf (5.0 s; no response; 4 x 4 shelf with exactly 8 objects and 5 gray-backed cells, plus director) -> Listen (2.8 s; no response; unchanged shelf and speaker cue) -> Click object (within 5.0 s; pointer response; instruction `Move the small blue ball one slot down.` and middle-sized blue ball highlighted only by a small cursor) -> Click destination (same 5.0 s window; pointer response; destination cell one row below target marked only by a small cursor) -> Fixation (0.5 s; no response; `+`)
- Director Control: Study shelf (5.0 s; no response; matched control shelf with unrelated purple diamond in the gray-backed competitor cell, plus director) -> Listen (2.8 s; no response; unchanged shelf and speaker cue) -> Click object (within 5.0 s; pointer response; instruction `Move the small blue ball one slot down.` and middle-sized blue ball highlighted only by a small cursor) -> Click destination (same 5.0 s window; pointer response; destination cell one row below target marked only by a small cursor) -> Fixation (0.5 s; no response; `+`)
- Rule Critical: Study shelf (5.0 s; no response; critical shelf with `IGNORE GRAY CELLS` badge and no person) -> Listen (2.8 s; no response; unchanged shelf and speaker cue) -> Click object (within 5.0 s; pointer response; instruction `Move the small blue ball one slot down.` and middle-sized blue ball highlighted only by a small cursor) -> Click destination (same 5.0 s window; pointer response; destination cell one row below target marked only by a small cursor) -> Fixation (0.5 s; no response; `+`)
- Rule Control: Study shelf (5.0 s; no response; control shelf with unrelated purple diamond, `IGNORE GRAY CELLS` badge, and no person) -> Listen (2.8 s; no response; unchanged shelf and speaker cue) -> Click object (within 5.0 s; pointer response; instruction `Move the small blue ball one slot down.` and middle-sized blue ball highlighted only by a small cursor) -> Click destination (same 5.0 s window; pointer response; destination cell one row below target marked only by a small cursor) -> Fixation (0.5 s; no response; `+`)

Visual requirements:
- White background, landscape orientation, crisp dark text, restrained condition accent colors.
- One horizontal row per condition or representative trial type.
- Each row contains 5 participant-screen snapshots connected by a subtle arrow.
- Each screen snapshot shows the visible stimulus or feedback, not internal variable names.
- Use gray participant-screen boxes, thin black arrows, consistent row spacing, and subtle row separators.
- Place timing labels under each screen in compact text.
- Place condition labels at the left of each row.
- Use short labels only; avoid paragraphs inside the image.
- Make all text legible at normal document preview size.
- Leave a clean blank header band across the top 15-18% of the image. This band is reserved for a fixed title, `Construct: ...` subtitle, and TaskBeacon logo lockup that will be added after generation.

Accuracy constraints:
- Do not invent phases, stimuli, condition names, keys, rewards, or timings.
- Do not add people except the single schematic director required in the two Director rows; do not add lab equipment, decorative scenes, logos, or unrelated icons.
- Do not draw the task title, construct subtitle, any logo, watermark, brand mark, or `TaskBeacon` text inside the generated image.
- Draw only the timeline content below the blank header band.
- Every shelf snapshot must contain exactly a 4 x 4 grid, exactly 8 objects, and exactly 5 gray-backed cells.
- Keep each object centered inside one shelf cell; never overlap objects, shelves, labels, arrows, or timing text.
- The director is outside the shelf and never covers a cell.
- If a detail is unknown, omit it rather than guessing.
- Preserve these exact terms where used: Director Critical, Director Control, Rule Critical, Rule Control, Study, Listen, Click object, Click destination, Fixation, 5.0 s, 2.8 s, 5.0 s max, 0.5 s, IGNORE GRAY CELLS, +

Style:
TaskBeacon scientific infographic style: clean vector-like raster image, organized spacing, gray screen boxes, restrained blue and violet accents, and a blank header-safe area.

Collapse equivalent conditions into representative rows and show variants as small parenthetical notes in the row label.

Revision request (round 2):
Keep the same task and overall timeline-collection structure.
Fix only these issues:
1. Every shelf in every snapshot must visibly have exactly 16 cells, exactly 8 objects, and exactly 5 gray-backed cells. The first generated draft incorrectly showed only 7 objects and too few gray cells.
2. Within each row, copy the same shelf, objects, gray cells, and context cue unchanged across Study, Listen, Click object, and Click destination. Keep the single director visible beside all four shelf snapshots in Director rows; keep `IGNORE GRAY CELLS` visible beside all four shelf snapshots in Rule rows.
3. The two clicks share one response window. Label Click object `selection window` and label Click destination `5.0 s total`; do not suggest two separate five-second windows.
Do not add new conditions, phases, stimuli, people, devices, logos, or decorative scenery.
Leave a clean blank top header band; the fixed title, `Construct: ...` subtitle, and TaskBeacon logo lockup will be added after generation.
Preserve the exact condition labels and timing labels from the prompt.

Revision request (round 3):
Keep the same four-row, five-column timeline layout and the corrected shared 5.0-second response window from round 2.
Fix only the shelf stimulus inventory, which was still incorrect in round 2:
1. Number the 4 x 4 shelf cells conceptually from 0 to 15, left-to-right and top-to-bottom. Do not print cell numbers.
2. In every Critical shelf, use gray-backed cells 0, 3, 6, 11, and 14. Draw exactly these 8 objects: orange square at cell 0; green triangle at cell 2; smallest blue circle at cell 3; middle blue circle at cell 5; yellow star at cell 6; pink diamond at cell 11; largest blue circle at cell 12; teal square at cell 14. No other objects.
3. In every Control shelf, use the identical cells, colors, and sizes, except replace only the smallest blue circle at cell 3 with one purple diamond. This means Critical visibly contains exactly three blue circles; Control visibly contains exactly two blue circles plus the purple diamond; both contain exactly eight objects.
4. Cell 9 is empty and is the destination. In Click object, place the cursor on the middle blue circle at cell 5. In Click destination, place the cursor in empty cell 9. Do not move or remove any object between phases.
5. Preserve this exact shelf unchanged in all four shelf snapshots within its row. Critical and Control may differ only at cell 3. Director and matching Rule shelves must be identical except for the director-versus-rule cue.
Do not add any shelf labels, cell numbers, extra icons, objects, people, devices, logos, or decorative scenery.
Leave the top 17% entirely blank for fixed post-processing.

Revision request (round 4):
Keep the excellent round-3 four-row timeline, typography, spacing, time labels, cursor positions, and condition colors.
Fix only the exact shelf layout and missing participant-facing instruction:
1. Treat each shelf as this literal four-row matrix. Preserve left-to-right order exactly.
   - Critical row 1: orange square on GRAY | empty white | green triangle on white | smallest blue circle on GRAY
   - Critical row 2: empty white | middle blue circle on white | yellow star on GRAY | empty white
   - Critical row 3: empty white | empty white destination | empty white | pink diamond on GRAY
   - Critical row 4: largest blue circle on white | empty white | teal square on GRAY | empty white
2. Control is the identical matrix, except the top-right smallest blue circle is replaced by one purple diamond. Change nothing else.
3. Make the five GRAY cells visibly medium gray and all eleven other cells white. There must be exactly five gray cells, in the matrix positions explicitly marked GRAY above.
4. In both Click object and Click destination cards, add a compact strip above the shelf reading exactly `Move the small blue ball one slot down.` Keep the strip inside the card and do not overlap the grid.
5. In Click object, cursor points to the middle blue circle at row 2, column 2. In Click destination, cursor points to the empty destination at row 3, column 2.
Do not reposition, add, remove, recolor, or resize any object between the four shelf snapshots in a condition row.
Do not alter the rest of round 3.

Revision request (round 5, final):
Preserve round 4 exactly: keep every shelf cell, gray background, object, object position, instruction strip, condition label, phase label, timing label, row spacing, arrow, director icon, rule badge, and color unchanged.
Fix only these two errors:
1. Remove the black mouse cursor from all four Listen cards. Listen has no response and must show only the unchanged shelf plus the speaker/listening cue outside the card. Cursors appear only in Click object and Click destination.
2. Put a centered black `+` in every Fixation card, not only the first row. All four Fixation cards must be identical and show `+` for 0.5 s.
Do not change or regenerate any other visual detail. Do not add new text, objects, icons, logos, or decorations. Keep the top 17% blank.
