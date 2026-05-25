# -*- coding: utf-8 -*-
"""Спільні константи та утиліти макету презентації FreelanceFlow."""
from __future__ import annotations

import hashlib
import random
from pathlib import Path

from PIL import Image, ImageEnhance
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "presentation_assets"
PROC = SRC / "processed"

DPI = 200
INSET = 0.045
LETTERBOX = (6, 8, 24)  # #060818
PICTURE = 13

C_BG = RGBColor(6, 8, 24)
C_PANEL = RGBColor(22, 32, 56)
C_ACCENT = RGBColor(124, 92, 255)
C_MINT = RGBColor(45, 212, 191)
C_TEXT = RGBColor(241, 245, 249)
C_MUTED = RGBColor(148, 163, 184)
C_ORANGE = RGBColor(251, 146, 60)

SW, SH = 13.333, 7.5
ML, MR, MT = 0.48, 0.48, 0.38
HDR_H = 0.92
CT = MT + HDR_H + 0.08
CW = SW - ML - MR
CH = SH - CT - 0.42
BULLET_W = 3.85
IMG_SPLIT_W = CW - BULLET_W - 0.32


def _in(x: float):
    return Inches(x)


def inner_box(box_w: float, box_h: float) -> tuple[float, float]:
    return box_w - 2 * INSET, box_h - 2 * INSET


def slot_px(box_w: float, box_h: float) -> tuple[int, int]:
    return max(2, int(box_w * DPI)), max(2, int(box_h * DPI))


def auto_trim_top(im: Image.Image, max_scan: int = 200) -> Image.Image:
    """Обрізати однорідну темну смугу зверху (адресний рядок / chrome)."""
    w, h = im.size
    step = max(1, w // 64)
    for y in range(min(max_scan, h - 80)):
        bright = []
        for x in range(0, w, step):
            r, g, b = im.getpixel((x, y))[:3]
            bright.append((r + g + b) / 3)
        if sum(bright) / len(bright) > 28:
            if y > 6:
                return im.crop((0, max(0, y - 4), w, h))
            return im
    return im


def fit_contain(im: Image.Image, tw: int, th: int) -> Image.Image:
    w, h = im.size
    scale = min(tw / w, th / h)
    nw, nh = max(1, int(w * scale)), max(1, int(h * scale))
    resized = im.resize((nw, nh), Image.Resampling.LANCZOS)
    canvas = Image.new("RGB", (tw, th), LETTERBOX)
    canvas.paste(resized, ((tw - nw) // 2, (th - nh) // 2))
    return canvas


def crop_cover(im: Image.Image, tw: int, th: int) -> Image.Image:
    w, h = im.size
    tr, sr = tw / th, w / h
    if sr > tr:
        nw = int(h * tr)
        im = im.crop(((w - nw) // 2, 0, (w + nw) // 2, h))
    else:
        nh = int(w / tr)
        im = im.crop((0, (h - nh) // 2, w, (h + nh) // 2))
    return im.resize((tw, th), Image.Resampling.LANCZOS)


def load_ui(name: str, *, trim: bool = True) -> Image.Image:
    src = SRC / name
    if not src.exists():
        src = ROOT / name
    im = Image.open(src).convert("RGB")
    if trim:
        im = auto_trim_top(im)
    return im


def prep_im(im: Image.Image, box_w: float, box_h: float, key: str, *, cover: bool = False) -> Path:
    iw, ih = inner_box(box_w, box_h)
    tw, th = slot_px(iw, ih)
    tag = f"{key}_{tw}x{th}_{'c' if cover else 'f'}"
    out = PROC / f"{tag}.png"
    im = crop_cover(im, tw, th) if cover else fit_contain(im, tw, th)
    im = ImageEnhance.Contrast(im).enhance(1.04)
    im = ImageEnhance.Sharpness(im).enhance(1.1)
    im.save(out, "PNG")
    return out


def prep_slot(
    name: str,
    box_w: float,
    box_h: float,
    *,
    key: str = "",
    cover: bool = False,
    trim: bool = True,
) -> Path:
    src = SRC / name
    if not src.exists():
        src = ROOT / name
    if not src.exists():
        return src
    im = load_ui(name, trim=trim) if trim else Image.open(src).convert("RGB")
    return prep_im(im, box_w, box_h, key or Path(name).stem, cover=cover)


def check_source_hashes() -> list[str]:
    warnings = []
    files = sorted(SRC.glob("0*.png"))
    seen: dict[str, str] = {}
    for p in files:
        h = hashlib.md5(p.read_bytes()).hexdigest()
        if h in seen:
            warnings.append(f"Duplicate screenshot: {p.name} == {seen[h]}")
        seen[h] = p.name
    return warnings


def clear_processed() -> None:
    PROC.mkdir(parents=True, exist_ok=True)
    for f in PROC.glob("*.png"):
        f.unlink(missing_ok=True)


def picture_dims(path: Path, box_w: float, box_h: float) -> tuple[float, float, float, float]:
    """Повертає (left_offset, top_offset, width, height) зі збереженням пропорцій PNG."""
    iw, ih = inner_box(box_w, box_h)
    with Image.open(path) as im:
        pw, ph = im.size
    if ph == 0 or pw == 0:
        return INSET, INSET, iw, ih
    img_ratio = pw / ph
    slot_ratio = iw / ih
    if abs(img_ratio - slot_ratio) < 0.005:
        return INSET, INSET, iw, ih
    if img_ratio > slot_ratio:
        w = iw
        h = iw / img_ratio
    else:
        h = ih
        w = ih * img_ratio
    return (box_w - w) / 2, (box_h - h) / 2, w, h


class Deck:
    def __init__(self):
        self.prs = Presentation()
        self.prs.slide_width = _in(SW)
        self.prs.slide_height = _in(SH)
        self.blank = self.prs.slide_layouts[6]

    def slide(self):
        return self.prs.slides.add_slide(self.blank)

    def save(self, target: Path) -> Path:
        try:
            self.prs.save(target)
            return target
        except PermissionError:
            alt = target.with_name(target.stem.replace("_FINAL", "_v4") + target.suffix)
            self.prs.save(alt)
            print(f"Note: {target.name} is open — saved as {alt.name}")
            return alt


def bg(sl, prs):
    r = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    r.fill.solid()
    r.fill.fore_color.rgb = C_BG
    r.line.fill.background()
    acc = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, _in(0.045))
    acc.fill.solid()
    acc.fill.fore_color.rgb = C_ACCENT
    acc.line.fill.background()
    random.seed(7)
    for _ in range(18):
        x, y = random.uniform(ML, SW - MR - 0.1), random.uniform(0.5, SH - 0.4)
        s = sl.shapes.add_shape(MSO_SHAPE.OVAL, _in(x), _in(y), _in(0.022), _in(0.022))
        s.fill.solid()
        s.fill.fore_color.rgb = C_MUTED
        s.fill.transparency = random.uniform(0.4, 0.78)
        s.line.fill.background()


def header(sl, title: str, sub: str = ""):
    tb = sl.shapes.add_textbox(_in(ML), _in(MT), _in(CW * 0.72), _in(0.48))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(30)
    p.font.bold = True
    p.font.color.rgb = C_TEXT
    if sub:
        sb = sl.shapes.add_textbox(_in(ML), _in(MT + 0.44), _in(CW), _in(0.34))
        sp = sb.text_frame.paragraphs[0]
        sp.text = sub
        sp.font.size = Pt(13)
        sp.font.color.rgb = C_MUTED


def header_compact(sl, title: str, sub: str = "") -> float:
    tb = sl.shapes.add_textbox(_in(ML), _in(MT + 0.02), _in(CW), _in(0.38))
    p = tb.text_frame.paragraphs[0]
    p.text = title
    p.font.size = Pt(26)
    p.font.bold = True
    p.font.color.rgb = C_TEXT
    if sub:
        sb = sl.shapes.add_textbox(_in(ML), _in(MT + 0.4), _in(CW), _in(0.28))
        sp = sb.text_frame.paragraphs[0]
        sp.text = sub
        sp.font.size = Pt(12)
        sp.font.color.rgb = C_MUTED
        return MT + 0.72
    return MT + 0.48


def content_height(top: float) -> float:
    return SH - top - 0.3


def panel(sl, l, t, w, h, border=C_ACCENT):
    p = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, _in(l), _in(t), _in(w), _in(h))
    p.fill.solid()
    p.fill.fore_color.rgb = C_PANEL
    p.fill.transparency = 0.08
    p.line.color.rgb = border
    p.line.width = Pt(1)
    return p


def pic(sl, path: Path, l, t, box_w, box_h, *, border=C_ACCENT, frame: bool = True):
    if not path.exists():
        if frame:
            panel(sl, l, t, box_w, box_h, border)
        return
    if frame:
        frame_shape = sl.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, _in(l), _in(t), _in(box_w), _in(box_h)
        )
        frame_shape.fill.solid()
        frame_shape.fill.fore_color.rgb = C_PANEL
        frame_shape.line.color.rgb = border
        frame_shape.line.width = Pt(1.5)
    ox, oy, pw, ph = picture_dims(path, box_w, box_h)
    sl.shapes.add_picture(
        str(path),
        _in(l + ox),
        _in(t + oy),
        width=_in(pw),
        height=_in(ph),
    )


def caption(sl, text: str, l, t, w, *, color=C_MINT, size=12):
    cb = sl.shapes.add_textbox(_in(l), _in(t), _in(w), _in(0.28))
    p = cb.text_frame.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.bold = True
    p.font.color.rgb = color


def bullets(sl, items, l, t, w, h, sz=15):
    panel(sl, l, t, w, h, C_MINT)
    box = sl.shapes.add_textbox(_in(l + 0.22), _in(t + 0.18), _in(w - 0.4), _in(h - 0.3))
    tf = box.text_frame
    tf.word_wrap = True
    for i, line in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line if line.startswith("•") else f"• {line}"
        p.font.size = Pt(sz)
        p.font.color.rgb = C_TEXT
        p.space_after = Pt(7)


def footer(sl, n: int, total: int):
    f = sl.shapes.add_textbox(_in(SW - MR - 0.9), _in(SH - 0.32), _in(0.8), _in(0.25))
    p = f.text_frame.paragraphs[0]
    p.text = f"{n}/{total}"
    p.font.size = Pt(10)
    p.font.color.rgb = C_MUTED
    p.alignment = PP_ALIGN.RIGHT


def arrow_right(sl, l, t, h, color=C_ACCENT):
    tb = sl.shapes.add_textbox(_in(l), _in(t + h / 2 - 0.18), _in(0.32), _in(0.36))
    p = tb.text_frame.paragraphs[0]
    p.text = "→"
    p.font.size = Pt(28)
    p.font.bold = True
    p.font.color.rgb = color
    p.alignment = PP_ALIGN.CENTER


def validate_pptx(path: Path, *, tolerance: float = 0.02) -> list[str]:
    prs = Presentation(path)
    errors: list[str] = []
    for si, slide in enumerate(prs.slides, 1):
        for sh in slide.shapes:
            if sh.shape_type != PICTURE:
                continue
            if sh.height == 0:
                continue
            try:
                px_w, px_h = sh.image.size
            except Exception:
                continue
            if px_h == 0:
                continue
            emu_ratio = sh.width / sh.height
            px_ratio = px_w / px_h
            if abs(emu_ratio - px_ratio) > tolerance:
                errors.append(
                    f"Slide {si}: aspect mismatch shape={emu_ratio:.3f} png={px_ratio:.3f}"
                )
            if emu_ratio > 5.0 or emu_ratio < 0.25:
                errors.append(f"Slide {si}: unusual aspect {emu_ratio:.2f}")
    return errors
