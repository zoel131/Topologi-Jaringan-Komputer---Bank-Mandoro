#!/usr/bin/env python3
"""Generate 1:1 pixel-aligned pastel colored boxes PNG for Packet Tracer Set Background Image."""

from __future__ import annotations

import json
from pathlib import Path

from PIL import Image, ImageDraw

ROOT_DIR = Path(__file__).resolve().parent.parent
PLAN_PATH = ROOT_DIR / "data" / "layout_plan.json"
OUT_PNG = ROOT_DIR / "LUARAN-DOSEN" / "assets" / "bg-kotak-bank-mandoro.png"

BORDER_COLORS = {
    "EXT": "#6B7280",
    "PUSAT": "#2563EB",
    "SLM": "#16A34A",
    "BTL": "#CA8A04",
    "GK": "#EA580C",
    "KP": "#9333EA",
    "YK": "#DB2777",
}


def draw_dashed_rect(draw: ImageDraw.ImageDraw, bbox: tuple[int, int, int, int], outline: str, width: int = 2, dash: int = 12) -> None:
    x0, y0, x1, y1 = bbox
    for x in range(x0, x1, dash * 2):
        draw.line([(x, y0), (min(x + dash, x1), y0)], fill=outline, width=width)
        draw.line([(x, y1), (min(x + dash, x1), y1)], fill=outline, width=width)
    for y in range(y0, y1, dash * 2):
        draw.line([(x0, y), (x0, min(y + dash, y1))], fill=outline, width=width)
        draw.line([(x1, y), (x1, min(y + dash, y1))], fill=outline, width=width)


def main() -> int:
    plan = json.loads(PLAN_PATH.read_text(encoding="utf-8"))
    boxes = plan["boxes"]

    img = Image.new("RGB", (4420, 2120), "#FFFFFF")
    draw = ImageDraw.Draw(img)

    for code, b in boxes.items():
        x0, y0, w, h = b["x"], b["y"], b["w"], b["h"]
        x1, y1 = x0 + w, y0 + h
        border = BORDER_COLORS.get(code, "#334155")
        draw.rounded_rectangle([(x0, y0), (x1, y1)], radius=20, fill=b["hex"], outline=border, width=3)

        # Sub-zone dashed boxes matching sub-labels
        if code in ("SLM", "BTL", "GK", "KP", "YK"):
            # VAULT sub-zone in bottom-right of each branch
            draw_dashed_rect(draw, (x0 + 805, y0 + 445, x0 + 1095, y0 + 550), outline="#DC2626", width=2)
        elif code == "PUSAT":
            # Server Farm sub-zone on right side of Pusat
            draw_dashed_rect(draw, (2540, 725, 3060, 1215), outline="#0F766E", width=2)
            # DMZ sub-zone
            draw_dashed_rect(draw, (2355, 620, 2675, 720), outline="#D97706", width=2)

    OUT_PNG.parent.mkdir(parents=True, exist_ok=True)
    img.save(OUT_PNG, optimize=True)
    print(f"Background PNG saved: {OUT_PNG} ({OUT_PNG.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
