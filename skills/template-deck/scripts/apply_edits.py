#!/usr/bin/env python3
"""Apply edits.json to a copy of a template .pptx.

- Never modifies the source file.
- Text edits use ORIGINAL slide numbers; slide selection is applied after
  the text edits, so numbering cannot shift under the edits.
- expected_text is verified before any change; a mismatch aborts the run
  unless --force is given.
- Whole-paragraph replacement keeps the first run's formatting and clears
  the remaining runs; a run-level edit touches only that run.

Usage: apply_edits.py <template.pptx> <edits.json> <out.pptx> [--force]
"""
from __future__ import annotations
import argparse, json, sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE


def walk(shapes):
    for sh in shapes:
        yield sh
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from walk(sh.shapes)


def find_shape(slide, shape_id):
    for sh in walk(slide.shapes):
        if sh.shape_id == shape_id:
            return sh
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("template")
    ap.add_argument("edits")
    ap.add_argument("out")
    ap.add_argument("--force", action="store_true")
    args = ap.parse_args()

    spec = json.load(open(args.edits, encoding="utf-8"))
    prs = Presentation(args.template)

    errors = []
    for e in spec.get("edits", []):
        slide = prs.slides[e["slide"] - 1]
        sh = find_shape(slide, e["shape_id"])
        if sh is None or not sh.has_text_frame:
            errors.append(f"slide {e['slide']}: shape {e['shape_id']} not found / no text frame")
            continue
        para = sh.text_frame.paragraphs[e["paragraph"]]
        run_idx = e.get("run")
        current = para.runs[run_idx].text if run_idx is not None else para.text
        expected = e.get("expected_text")
        if expected is not None and current != expected and not args.force:
            errors.append(f"slide {e['slide']} shape {e['shape_id']} p{e['paragraph']}: "
                          f"expected {expected!r}, found {current!r}")
            continue
        if run_idx is not None:
            para.runs[run_idx].text = e["new_text"]
        elif para.runs:
            para.runs[0].text = e["new_text"]
            for r in para.runs[1:]:
                r.text = ""
        else:
            para.text = e["new_text"]

    if errors:
        print("ABORTED, nothing saved:")
        for err in errors:
            print(" -", err)
        sys.exit(1)

    selected = spec.get("selected_slides")
    if selected:
        keep = set(selected)
        sld_lst = prs.slides._sldIdLst
        for idx in range(len(sld_lst) - 1, -1, -1):
            if (idx + 1) not in keep:
                prs.part.drop_rel(sld_lst[idx].rId)
                del sld_lst[idx]

    prs.save(args.out)
    print(f"saved {args.out}: {len(prs.slides._sldIdLst)} slides, "
          f"{len(spec.get('edits', []))} edits applied")


if __name__ == "__main__":
    main()
