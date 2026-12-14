#!/usr/bin/env python3
"""Pre-flight overflow check: given inventory.json + edits.json, estimate
whether each new text fits its slot. Advisory only — never blocks.

Usage: capacity.py <inventory.json> <edits.json>
"""
from __future__ import annotations
import argparse, json, math


def vw_of(s: str) -> float:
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


def est_lines(text: str, chars_per_line: int) -> int:
    lines = 0
    for seg in text.split("\n"):
        lines += max(math.ceil(vw_of(seg) / chars_per_line), 1) if seg else 1
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inventory")
    ap.add_argument("edits")
    args = ap.parse_args()

    inv = json.load(open(args.inventory, encoding="utf-8"))
    edits = json.load(open(args.edits, encoding="utf-8"))

    slots = {}
    for s in inv["slides"]:
        for slot in s["slots"]:
            for p in slot["paragraphs"]:
                slots[(s["slide"], slot["shape_id"], p["paragraph"])] = p

    problems = 0
    for e in edits.get("edits", []):
        key = (e["slide"], e["shape_id"], e["paragraph"])
        p = slots.get(key)
        label = f"slide {e['slide']} shape {e['shape_id']} p{e['paragraph']}"
        if p is None:
            print(f"MISSING  {label}: slot not found in inventory")
            problems += 1
            continue
        cap = p.get("capacity")
        if not cap:
            print(f"UNKNOWN  {label}: font size unresolved, cannot estimate "
                  f"(new text vw={vw_of(e['new_text']):.0f})")
            continue
        lines = est_lines(e["new_text"], cap["chars_per_line_vw"])
        if lines > cap["max_lines"]:
            print(f"OVERFLOW {label}: needs ~{lines} lines, box fits {cap['max_lines']} "
                  f"(vw {vw_of(e['new_text']):.0f} > {cap['max_vw']}) -> rewrite shorter or use a bigger layout")
            problems += 1
        elif lines == cap["max_lines"]:
            print(f"TIGHT    {label}: ~{lines}/{cap['max_lines']} lines")
        else:
            print(f"ok       {label}: ~{lines}/{cap['max_lines']} lines")
    print(f"\n{problems} problem(s) out of {len(edits.get('edits', []))} edits")


if __name__ == "__main__":
    main()
