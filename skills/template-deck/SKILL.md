---
name: template-deck
description: Build a presentation from the user's own template by replacing text and chart data only, keeping layout, colours, fonts, and sizes untouched. Use when a deck must match an existing house template exactly.
---

# Template Deck

Use the user's own or licensed template as the base and replace only the content: **text and chart data change; layout, colours, fonts, and font sizes do not.** Whatever the template looks like, the result looks like that — with new words in it.

This skill is for applying an existing template. It is not for designing a deck from scratch or for argument structure; settle the content first, then fit it into the template.

## The five steps

### 1. Inventory the template

Run `scripts/inventory.py <template.pptx> -o inventory.json`. For every slide it lists each text slot: slide number, `shape_id`, paragraph/run structure, current text, font size, box geometry, and a rough capacity estimate (visual width per line, maximum lines).

Assign each slide a role from its layout: cover, agenda, section divider, content, ending, or promo (the template's own advertising, instructions, or "thanks for downloading" pages). A large centred title alone on a page is usually a cover or divider; "Contents" plus section numbers is an agenda; a small section label on top with a multi-column body is content. **Promo pages are never used.**

### 2. Map content to roles and select slides

- Content follows the roles the template actually has. No cover page means the deck starts on a content page; no ending page means it ends on the last content page. Never dress a content page up as a cover or a thank-you slide — that breaks visual consistency.
- If you rename a section on the agenda page, rename it in the matching divider and page headers too.
- Record the chosen pages as `selected_slides` (original template slide numbers, 1-based).

### 3. Write edits.json and pre-check capacity

```json
{
  "selected_slides": [1, 2, 5, 6],
  "edits": [
    {"slide": 1, "shape_id": 12, "paragraph": 0, "expected_text": "Original title", "new_text": "New title"},
    {"slide": 2, "shape_id": 8, "paragraph": 1, "run": 0, "new_text": "..."}
  ]
}
```

- An address is slide + shape_id + paragraph (+ optional run). No run means whole-paragraph replacement: the new text goes into the first run, keeping its font, size, and colour, and the remaining runs are cleared. With a run, only that run changes.
- `expected_text` is mandatory. It is checked against the template before anything is applied; a mismatch means the inventory is stale or the address is wrong — stop and report instead of forcing the edit.
- Every slot you use gets an edit. No template placeholder text survives.
- Run `scripts/capacity.py inventory.json edits.json` to estimate whether each new text fits its box, using visual width (CJK/fullwidth = 1, ASCII ≈ 0.5, space ≈ 0.35; one unit ≈ one font-size width) with box width, height, and line spacing.
- **Overflow is fixed in this order: rewrite tighter, then move to a larger layout or page. Never truncate with an ellipsis to fit, and never shrink the font size to fit.** Slight overflow is acceptable; a cut-off half-sentence is not.
- Same-level headings keep the template's original size across the whole deck. Control length by wording, not by size.

### 4. Generate

Run `scripts/apply_edits.py <template.pptx> edits.json <out.pptx>`:

- The source template file is never modified; output is always a new file.
- Text edits are applied by original slide number first, then unselected slides are deleted. Reversing the order shifts the numbering.
- An `expected_text` mismatch aborts the run and reports. `--force` skips the check — use it rarely and knowingly.

### 5. Verify the result

- With LibreOffice available, render every slide to an image and look: leftover placeholder text, overflow, broken lines, inconsistent section names, page order.
- Without rendering, read the finished deck back with python-pptx slide by slide and re-run the capacity check.
- Fix problems in edits.json and regenerate. Never hand-edit the output file.

## Charts and decorative graphics

- Native template charts get new data only — category names and series values — never a new chart type or style. Check that the category count does not exceed the original chart's capacity.
- Decorative graphics (donut progress rings, flags, progress-bar shapes) do not update with the text. On such pages, either update the graphic to match or do not use the page to express a number.

## Requirements

Python 3 with `python-pptx` installed. The three scripts in `scripts/` (`inventory.py`, `capacity.py`, `apply_edits.py`) are self-contained and need nothing else.
