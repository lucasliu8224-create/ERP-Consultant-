#!/usr/bin/env python3
"""Inventory a .pptx template: every slide, every text slot, with the
physical address (shape_id / paragraph / run), current text, font size,
box geometry and a rough capacity estimate.

Usage: inventory.py <template.pptx> [-o inventory.json]
"""
from __future__ import annotations
import argparse, json, math, sys
from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

EMU_PT = 12700  # 1 pt in EMU


def vw_of(s: str) -> float:
    """Visual width in em units: CJK/fullwidth 1.0, ascii 0.5, space 0.35."""
    w = 0.0
    for c in s:
        if "\u4e00" <= c <= "\u9fff" or "\u3000" <= c <= "\u303f" or "\uff00" <= c <= "\uffef":
            w += 1.0
        elif c == " ":
            w += 0.35
        elif c.isascii():
            w += 0.5
        else:
            w += 0.8
    return w


def walk(shapes):
    for sh in shapes:
        yield sh
        if sh.shape_type == MSO_SHAPE_TYPE.GROUP:
            yield from walk(sh.shapes)


def para_size_pt(para):
    if para.font is not None and para.font.size is not None:
        return para.font.size.pt
    for r in para.runs:
        if r.font.size is not None:
            return r.font.size.pt
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pptx")
    ap.add_argument("-o", "--out")
    args = ap.parse_args()

    prs = Presentation(args.pptx)
    doc = {
        "source": args.pptx,
        "slide_size_cm": [round(prs.slide_width / 360000, 2), round(prs.slide_height / 360000, 2)],
        "slide_count": len(prs.slides._sldIdLst),
        "slides": [],
    }
    for si, slide in enumerate(prs.slides, 1):
        s_entry = {"slide": si, "slots": []}
        for sh in walk(slide.shapes):
            if not sh.has_text_frame:
                continue
            tf = sh.text_frame
            if not tf.text.strip():
                continue
            box_w_pt = sh.width / EMU_PT
            box_h_pt = sh.height / EMU_PT
            ml = (tf.margin_left or 91440) / EMU_PT
            mr = (tf.margin_right or 91440) / EMU_PT
            mt = (tf.margin_top or 45720) / EMU_PT
            mb = (tf.margin_bottom or 45720) / EMU_PT
            avail_w = max(box_w_pt - ml - mr, 1.0)
            avail_h = max(box_h_pt - mt - mb, 1.0)
            paras = []
            for pi, para in enumerate(tf.paragraphs):
                size = para_size_pt(para)
                cap = None
                if size:
                    cpl = max(int(avail_w / size), 1)          # vw units per line
                    line_h = size * (para.line_spacing if para.line_spacing else 1.2)
                    cap = {"chars_per_line_vw": cpl,
                           "max_lines": max(int(avail_h / line_h), 1),
                           "max_vw": cpl * max(int(avail_h / line_h), 1)}
                paras.append({
                    "paragraph": pi,
                    "text": para.text,
                    "vw": round(vw_of(para.text), 1),
                    "font_size_pt": size,
                    "capacity": cap,
                    "runs": [{"run": ri, "text": r.text,
                              "font_size_pt": r.font.size.pt if r.font.size else None}
                             for ri, r in enumerate(para.runs)],
                })
            s_entry["slots"].append({
                "shape_id": sh.shape_id,
                "name": sh.name,
                "shape_type": str(sh.shape_type),
                "box_cm": [round(sh.width / 360000, 1), round(sh.height / 360000, 1)],
                "pos_cm": [round(sh.left / 360000, 1), round(sh.top / 360000, 1)],
                "paragraphs": paras,
            })
        doc["slides"].append(s_entry)

    text = json.dumps(doc, ensure_ascii=False, indent=1)
    if args.out:
        open(args.out, "w", encoding="utf-8").write(text)
        print(f"wrote {args.out}: {doc['slide_count']} slides")
    else:
        print(text)


if __name__ == "__main__":
    main()
