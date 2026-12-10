#!/usr/bin/env python3
"""
Generate a crisp 1280x640 (2:1) GitHub Social Preview & Twitter Card image
directly from the README two-layer Planner -> Worker Mermaid architecture.
Uses 2x supersampling (2560x1280 -> LANCZOS downsample) for vector-like edges.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1280, 640
S = 2  # 2x supersampling
SW, SH = W * S, H * S

FONT_DIR = Path(r"C:\Windows\Fonts")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size * S)


def draw_glow(base: Image.Image, cx: int, cy: int, rx: int, ry: int, rgba: tuple[int, int, int, int], blur: int):
    layer = Image.new("RGBA", (SW, SH), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=rgba)
    layer = layer.filter(ImageFilter.GaussianBlur(radius=blur * S))
    base.alpha_composite(layer)


def draw_arrow_head(d: ImageDraw.ImageDraw, x: float, y: float, direction: str, color: str, size: int = 8):
    sz = size * S
    px, py = x * S, y * S
    if direction == "right":
        pts = [(px, py), (px - sz * 1.25, py - sz * 0.72), (px - sz * 1.25, py + sz * 0.72)]
    elif direction == "down":
        pts = [(px, py), (px - sz * 0.72, py - sz * 1.25), (px + sz * 0.72, py - sz * 1.25)]
    elif direction == "left":
        pts = [(px, py), (px + sz * 1.25, py - sz * 0.72), (px + sz * 1.25, py + sz * 0.72)]
    else:
        pts = [(px, py), (px - sz * 0.72, py + sz * 1.25), (px + sz * 0.72, py + sz * 1.25)]
    d.polygon(pts, fill=color)


def draw_polyline(d: ImageDraw.ImageDraw, pts: list[tuple[float, float]], color: str, width: float = 2.5):
    scaled = [(x * S, y * S) for x, y in pts]
    d.line(scaled, fill=color, width=int(round(width * S)), joint="curve")


def draw_pill(d: ImageDraw.ImageDraw, cx: float, cy: float, text: str, fnt, fg: str, bg: str, border: str, px: int = 12, py: int = 5):
    bbox = d.textbbox((0, 0), text, font=fnt)
    tw, th = (bbox[2] - bbox[0]) / S, (bbox[3] - bbox[1]) / S
    x0, y0 = cx - tw / 2 - px, cy - th / 2 - py
    x1, y1 = cx + tw / 2 + px, cy + th / 2 + py
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=((y1 - y0) / 2) * S, fill=bg, outline=border, width=int(1.5 * S))
    d.text((cx * S, (cy - 1) * S), text, font=fnt, fill=fg, anchor="mm")


def draw_card(
    d: ImageDraw.ImageDraw,
    x0: float, y0: float, x1: float, y1: float,
    tag: str, title_lines: list[str], sub_lines: list[str],
    fill: str, border: str, tag_fg: str, tag_bg: str,
    title_fg: str = "#F8FAFC", sub_fg: str = "#94A3B8",
    border_w: float = 2.0, radius: int = 14
):
    d.rounded_rectangle([x0 * S, y0 * S, x1 * S, y1 * S], radius=radius * S, fill=fill, outline=border, width=int(border_w * S))
    cx = (x0 + x1) / 2
    f_tag = font("consolab.ttf", 11)
    f_title = font("segoeuib.ttf", 17)
    f_sub = font("segoeui.ttf", 13)

    # Top tag pill
    tag_y = y0 + 21
    bbox = d.textbbox((0, 0), tag, font=f_tag)
    tw, th = (bbox[2] - bbox[0]) / S, (bbox[3] - bbox[1]) / S
    d.rounded_rectangle(
        [(cx - tw / 2 - 9) * S, (tag_y - th / 2 - 4) * S, (cx + tw / 2 + 9) * S, (tag_y + th / 2 + 4) * S],
        radius=9 * S, fill=tag_bg
    )
    d.text((cx * S, (tag_y - 0.5) * S), tag, font=f_tag, fill=tag_fg, anchor="mm")

    # Title + Subtext vertically centered in remaining area
    body_top = y0 + 36
    body_bot = y1 - 10
    title_lh = 21
    sub_lh = 17
    gap = 6 if sub_lines else 0
    total_h = len(title_lines) * title_lh + gap + len(sub_lines) * sub_lh
    cur_y = body_top + (body_bot - body_top - total_h) / 2 + title_lh / 2

    for line in title_lines:
        d.text((cx * S, cur_y * S), line, font=f_title, fill=title_fg, anchor="mm")
        cur_y += title_lh
    cur_y += gap - title_lh / 2 + sub_lh / 2
    for line in sub_lines:
        d.text((cx * S, cur_y * S), line, font=f_sub, fill=sub_fg, anchor="mm")
        cur_y += sub_lh


def main():
    img = Image.new("RGBA", (SW, SH), "#080C17")

    # Ambient radial glows
    draw_glow(img, 325, 355, 240, 170, (20, 184, 166, 38), 75)
    draw_glow(img, 885, 270, 200, 130, (56, 189, 248, 28), 70)
    draw_glow(img, 885, 435, 200, 130, (167, 139, 250, 28), 70)
    draw_glow(img, 1120, 355, 210, 175, (96, 165, 250, 36), 80)

    d = ImageDraw.Draw(img)

    # Subtle architectural dot grid
    for gx in range(32, W - 20, 28):
        for gy in range(32, H - 20, 28):
            d.ellipse([(gx - 1) * S, (gy - 1) * S, (gx + 1) * S, (gy + 1) * S], fill="#172036")

    # Subtle outer container frame (safe for 1.91:1 Twitter & 2:1 GitHub)
    d.rounded_rectangle([24 * S, 20 * S, (W - 24) * S, (H - 20) * S], radius=20 * S, outline="#1E293B", width=int(1.5 * S))

    # --- HEADER (y: 46..152) ---
    f_badge = font("consolab.ttf", 12)
    f_h1 = font("segoeuib.ttf", 38)
    f_sub = font("segoeui.ttf", 17)
    f_repo = font("consola.ttf", 14)

    # Left badge
    badge_txt = "META-PROMPT v2.1  ·  DYNAMIC COMPILATION"
    bb = d.textbbox((0, 0), badge_txt, font=f_badge)
    btw = (bb[2] - bb[0]) / S
    d.rounded_rectangle([64 * S, 46 * S, (64 + btw + 24) * S, 72 * S], radius=13 * S, fill="#0D262B", outline="#14B8A6", width=int(1.2 * S))
    d.text(((64 + 12) * S, 58.5 * S), badge_txt, font=f_badge, fill="#2DD4BF", anchor="lm")

    # Right GitHub repo pill
    repo_txt = "github.com/cabal312512/prompt-architect-meta-prompt"
    rb = d.textbbox((0, 0), repo_txt, font=f_repo)
    rtw = (rb[2] - rb[0]) / S
    rx0 = W - 64 - rtw - 26
    d.rounded_rectangle([rx0 * S, 46 * S, (W - 64) * S, 74 * S], radius=14 * S, fill="#0F172A", outline="#283548", width=int(1.2 * S))
    d.text(((rx0 + 13) * S, 60 * S), repo_txt, font=f_repo, fill="#94A3B8", anchor="lm")

    # Title & subtitle
    d.text((64 * S, 102 * S), "Prompt Architect Meta-Prompt", font=f_h1, fill="#F8FAFC", anchor="lm")
    d.text(
        (64 * S, 138 * S),
        "Decouple general prompting rules from execution — zero attention dilution, zero formalism, native search intact.",
        font=f_sub, fill="#94A3B8", anchor="lm"
    )

    # Subtle divider
    d.line([64 * S, 162 * S, (W - 64) * S, 162 * S], fill="#1E293B", width=int(1 * S))

    # --- FLOWCHART DIAGRAM (y: 185..520, x: 64..1216) ---
    # Coordinates
    cy_mid = 362

    # Col 1: Rough User Intent
    c1 = (64, 294, 212, 430)
    # Col 2: Planner AI Layer
    c2 = (244, 286, 408, 438)
    # Col 3: Fatal Gap? Diamond
    dx, dy, drx, dry = 486, cy_mid, 46, 48
    # Col 4: Dynamic Router
    c4 = (580, 286, 744, 438)
    # Col 5: Stacked Branches (Chat & Agent/IDE)
    c5_top = (786, 212, 994, 336)
    c5_bot = (786, 388, 994, 512)
    # Col 6: Worker Model
    c6 = (1036, 282, 1216, 442)

    # Connectors FIRST (underneath cards)
    # 1 -> 2
    draw_polyline(d, [(c1[2], cy_mid), (c2[0] - 4, cy_mid)], "#475569", 2.4)
    draw_arrow_head(d, c2[0] - 1, cy_mid, "right", "#64748B", 7)

    # 2 -> 3 (diamond left)
    draw_polyline(d, [(c2[2], cy_mid), (dx - drx - 4, cy_mid)], "#14B8A6", 2.4)
    draw_arrow_head(d, dx - drx - 1, cy_mid, "right", "#2DD4BF", 7)

    # 3 -> 1 feedback loop (Yes)
    loop_y = 216
    c1_cx = (c1[0] + c1[2]) / 2
    draw_polyline(d, [(dx, dy - dry), (dx, loop_y), (c1_cx, loop_y), (c1_cx, c1[1] - 4)], "#F59E0B", 2.2)
    draw_arrow_head(d, c1_cx, c1[1] - 1, "down", "#F59E0B", 7)
    draw_pill(d, (dx + c1_cx) / 2, loop_y, "Yes: 1–3 Qs + defaults", font("consolab.ttf", 12), "#FCD34D", "#231B0B", "#B45309", px=12, py=5)

    # 3 -> 4 (No)
    draw_polyline(d, [(dx + drx, cy_mid), (c4[0] - 4, cy_mid)], "#14B8A6", 2.4)
    draw_arrow_head(d, c4[0] - 1, cy_mid, "right", "#2DD4BF", 7)
    draw_pill(d, (dx + drx + c4[0]) / 2 - 2, cy_mid - 20, "No", font("consolab.ttf", 11), "#5EEAD4", "#0D262B", "#0F766E", px=8, py=3)

    # 4 -> 5_top & 5_bot (clean orthogonal split)
    fork_x = (c4[2] + c5_top[0]) / 2
    t_cy = (c5_top[1] + c5_top[3]) / 2
    b_cy = (c5_bot[1] + c5_bot[3]) / 2
    draw_polyline(d, [(c4[2], cy_mid), (fork_x, cy_mid), (fork_x, t_cy), (c5_top[0] - 4, t_cy)], "#38BDF8", 2.4)
    draw_arrow_head(d, c5_top[0] - 1, t_cy, "right", "#38BDF8", 7)
    draw_polyline(d, [(fork_x, cy_mid), (fork_x, b_cy), (c5_bot[0] - 4, b_cy)], "#A78BFA", 2.4)
    draw_arrow_head(d, c5_bot[0] - 1, b_cy, "right", "#A78BFA", 7)

    # 5_top & 5_bot -> 6 (clean orthogonal merge)
    merge_x = (c5_top[2] + c6[0]) / 2
    draw_polyline(d, [(c5_top[2], t_cy), (merge_x, t_cy), (merge_x, cy_mid), (c6[0] - 4, cy_mid)], "#60A5FA", 2.4)
    draw_polyline(d, [(c5_bot[2], b_cy), (merge_x, b_cy), (merge_x, cy_mid)], "#818CF8", 2.4)
    draw_arrow_head(d, c6[0] - 1, cy_mid, "right", "#60A5FA", 7)

    # Cards ON TOP
    draw_card(
        d, *c1,
        tag="INPUT", title_lines=["Rough User", "Intent"], sub_lines=["Lazy 1–2", "Sentences"],
        fill="#111827", border="#475569", tag_fg="#CBD5E1", tag_bg="#1E293B", border_w=1.8
    )
    draw_card(
        d, *c2,
        tag="PLANNER AI", title_lines=["Planner AI", "Layer"], sub_lines=["Holds General", "Meta-Rules Once"],
        fill="#0C2229", border="#14B8A6", tag_fg="#5EEAD4", tag_bg="#133A42", border_w=2.4
    )

    # Decision Diamond
    diamond_pts = [(dx * S, (dy - dry) * S), ((dx + drx) * S, dy * S), (dx * S, (dy + dry) * S), ((dx - drx) * S, dy * S)]
    d.polygon(diamond_pts, fill="#241A0A", outline="#F59E0B")
    # Thicker crisp diamond border
    draw_polyline(d, [(dx, dy - dry), (dx + drx, dy), (dx, dy + dry), (dx - drx, dy), (dx, dy - dry)], "#F59E0B", 2.3)
    f_dia = font("segoeuib.ttf", 15)
    d.text((dx * S, (dy - 9) * S), "Fatal", font=f_dia, fill="#FEF3C7", anchor="mm")
    d.text((dx * S, (dy + 10) * S), "Gap?", font=f_dia, fill="#FEF3C7", anchor="mm")

    draw_card(
        d, *c4,
        tag="ROUTER", title_lines=["Dynamic", "Router"], sub_lines=["Difficulty · Model", "& Environment"],
        fill="#111C2E", border="#0EA5E9", tag_fg="#7DD3FC", tag_bg="#13324D", border_w=2.0
    )
    draw_card(
        d, *c5_top,
        tag="CHAT MODE", title_lines=["Lean Chat Prompt"], sub_lines=["Zero-Shot · Rubric", "Contrastive Anchors"],
        fill="#0F1D32", border="#38BDF8", tag_fg="#7DD3FC", tag_bg="#16324F", border_w=2.0
    )
    draw_card(
        d, *c5_bot,
        tag="AGENT / IDE", title_lines=["Lean Agent Ticket"], sub_lines=["Parallel Reads · Minimal", "Verify · Stop-Loss"],
        fill="#1A1533", border="#A78BFA", tag_fg="#DDD6FE", tag_bg="#2E2257", border_w=2.0
    )
    draw_card(
        d, *c6,
        tag="WORKER AI", title_lines=["Worker", "Model"], sub_lines=["Clean Context &", "Native Search Intact"],
        fill="#101B38", border="#60A5FA", tag_fg="#93C5FD", tag_bg="#1B3163", border_w=2.5
    )

    # --- FOOTER STRIP (y: 548..598) ---
    d.line([64 * S, 544 * S, (W - 64) * S, 544 * S], fill="#1E293B", width=int(1 * S))
    f_foot = font("consola.ttf", 13)
    f_foot_b = font("consolab.ttf", 13)

    chips = [
        ("NO PEP TALKS", "#F87171"),
        ("NO STATIC BLOAT", "#FBBF24"),
        ("NO FORMALISM", "#34D399"),
        ("EVIDENCE-BACKED (2025–2026)", "#60A5FA"),
    ]
    cx_chip = 64
    for label, dot_col in chips:
        d.ellipse([cx_chip * S, 567 * S, (cx_chip + 8) * S, 575 * S], fill=dot_col)
        d.text(((cx_chip + 15) * S, 571 * S), label, font=f_foot_b, fill="#CBD5E1", anchor="lm")
        lb = d.textbbox((0, 0), label, font=f_foot_b)
        cx_chip += (lb[2] - lb[0]) / S + 44

    d.text(((W - 64) * S, 571 * S), "MIT License  ·  Chat + Agent/IDE", font=f_foot, fill="#64748B", anchor="rm")

    # Downsample cleanly to exact 1280x640 RGB PNG
    final = img.convert("RGB").resize((W, H), Image.Resampling.LANCZOS)
    out_dir = Path(r"f:\temp1\prompt-architect-meta-prompt\assets")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "social-preview.png"
    final.save(out_path, format="PNG", optimize=True)
    print(f"Saved: {out_path} ({final.size[0]}x{final.size[1]}, {out_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
