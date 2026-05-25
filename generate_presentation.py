# -*- coding: utf-8 -*-
"""
FreelanceFlow — презентація (PPTX + PDF).
  python capture_screenshots.py
  python generate_presentation.py
"""
from __future__ import annotations

from pathlib import Path

from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

from presentation.layout import (
    ROOT,
    ML,
    MT,
    MR,
    SW,
    SH,
    CT,
    CW,
    CH,
    BULLET_W,
    IMG_SPLIT_W,
    C_ACCENT,
    C_MINT,
    C_TEXT,
    C_MUTED,
    C_ORANGE,
    Deck,
    bg,
    header,
    header_compact,
    content_height,
    panel,
    pic,
    caption,
    bullets,
    footer,
    arrow_right,
    load_ui,
    prep_im,
    prep_slot,
    check_source_hashes,
    clear_processed,
    validate_pptx,
    _in,
)

OUT_PPTX = ROOT / "FreelanceFlow_Presentation_FINAL.pptx"
OUT_PDF = ROOT / "FreelanceFlow_Presentation_FINAL.pdf"


def build():
    for w in check_source_hashes():
        print(w)

    clear_processed()

    split_h = CH
    ui_login = load_ui("01_login.png", trim=False)
    ui_const = load_ui("02_constellation.png")
    ui_kanban = load_ui("03_kanban.png")
    ui_invoices = load_ui("04_invoices.png")
    ui_settings = load_ui("05_settings.png")

    # Slide 4/5 — content top після compact header + subtitle
    ct_compact = MT + 0.72
    prod_label_h = 0.26
    prod_gap = 0.14
    prod_avail_h = content_height(ct_compact) - 2 * prod_label_h - prod_gap
    prod_cell_h = (prod_avail_h - prod_gap) / 2
    prod_cell_w = (CW - prod_gap) / 2
    prod_images = [
        prep_im(ui_const, prod_cell_w, prod_cell_h, "grid_const", cover=True),
        prep_im(ui_kanban, prod_cell_w, prod_cell_h, "grid_kanban", cover=True),
        prep_im(ui_invoices, prod_cell_w, prod_cell_h, "grid_inv", cover=True),
        prep_im(ui_settings, prod_cell_w, prod_cell_h, "grid_set", cover=True),
    ]

    # Slide 5 — 3 steps in a row
    ct_demo = ct_compact
    demo_label_h = 0.32
    demo_arrow_w = 0.34
    demo_col_gap = 0.14
    demo_avail_w = CW - 2 * demo_arrow_w - 2 * demo_col_gap
    demo_step_w = demo_avail_w / 3
    demo_img_h = content_height(ct_demo) - demo_label_h - 0.08
    img_d1 = prep_im(ui_const, demo_step_w, demo_img_h, "d1", cover=True)
    img_d2 = prep_im(ui_kanban, demo_step_w, demo_img_h, "d2", cover=True)
    img_d3 = prep_im(ui_invoices, demo_step_w, demo_img_h, "d3", cover=True)

    img_login = prep_im(ui_login, IMG_SPLIT_W, split_h, "login", cover=False)
    img_const = prep_im(ui_const, IMG_SPLIT_W, split_h, "const", cover=True)
    title_text_w = 4.9
    title_img_l = ML + title_text_w + 0.38
    title_img_w = SW - MR - title_img_l
    title_img_t, title_img_h = 0.42, SH - 0.42 - 0.42
    img_title = prep_im(ui_const, title_img_w, title_img_h, "title", cover=True)
    img_stack = prep_im(ui_settings, 5.35, CH, "stack", cover=True)
    img_gantt = prep_slot("Gantt_Chart.png", IMG_SPLIT_W, CH, key="gantt", trim=False, cover=True)
    img_risk_side = prep_im(ui_invoices, 4.15, CH - 1.95, "risk_side", cover=True)
    img_close = prep_im(ui_const, SW, SH, "close_full", cover=True)

    TOTAL = 10
    d = Deck()
    n = 0

    # 1 Титул
    n += 1
    s = d.slide()
    bg(s, d.prs)
    panel(s, ML, 1.45, title_text_w, 4.5, C_ACCENT)
    t = s.shapes.add_textbox(_in(ML + 0.32), _in(1.72), _in(title_text_w - 0.5), _in(3.75))
    pic(s, img_title, title_img_l, title_img_t, title_img_w, title_img_h, border=C_MUTED)
    fade = s.shapes.add_shape(
        MSO_SHAPE.RECTANGLE,
        _in(title_img_l - 0.55),
        _in(title_img_t),
        _in(0.55),
        _in(title_img_h),
    )
    fade.fill.solid()
    fade.fill.fore_color.rgb = RGBColor(6, 8, 24)
    fade.fill.transparency = 0.35
    fade.line.fill.background()
    tf = t.text_frame
    tf.paragraphs[0].text = "FreelanceFlow"
    tf.paragraphs[0].font.size = Pt(40)
    tf.paragraphs[0].font.bold = True
    tf.paragraphs[0].font.color.rgb = C_TEXT
    p2 = tf.add_paragraph()
    p2.text = "Сузір'я контрактів"
    p2.font.size = Pt(24)
    p2.font.color.rgb = C_ACCENT
    p2.space_before = Pt(10)
    p3 = tf.add_paragraph()
    p3.text = "Управління ІТ-проєктами · НУЛП · 2026"
    p3.font.size = Pt(13)
    p3.font.color.rgb = C_MUTED
    p3.space_before = Pt(18)
    p4 = tf.add_paragraph()
    p4.text = "Роман Звір · Святослав Мельник · ПП-37"
    p4.font.size = Pt(14)
    p4.font.color.rgb = C_TEXT
    p4.space_before = Pt(8)
    p5 = tf.add_paragraph()
    p5.text = "Керівник: Денисюк П.Ю."
    p5.font.size = Pt(12)
    p5.font.color.rgb = C_MUTED
    footer(s, n, TOTAL)

    # 2 Проблема — login
    n += 1
    s = d.slide()
    bg(s, d.prs)
    header(s, "Проблема", "Фрілансер без єдиної карти уваги")
    bullets(
        s,
        [
            "Кілька контрактів — хаос вкладок і таблиць",
            "Невидно, кому мало часу цього тижня",
            "Фінанси на головному екрані відволікають",
            "Звіт замовнику збирається вручну",
        ],
        ML, CT, BULLET_W, CH,
    )
    pic(s, img_login, ML + BULLET_W + 0.32, CT, IMG_SPLIT_W, split_h)
    footer(s, n, TOTAL)

    # 3 Рішення
    n += 1
    s = d.slide()
    bg(s, d.prs)
    header(s, "Рішення", "Карта уваги, не банківський дашборд")
    bullets(
        s,
        [
            "Клієнт = зірка · яскравість = години / 7 днів",
            "Місії: Очікування → У польоті → Здано",
            "Таймер прив'язаний до місії",
            "PDF-звіти — окремий розділ",
        ],
        ML, CT, BULLET_W, CH,
    )
    pic(s, img_const, ML + BULLET_W + 0.32, CT, IMG_SPLIT_W, split_h)
    footer(s, n, TOTAL)

    # 4 Продукт — 2×2
    n += 1
    s = d.slide()
    bg(s, d.prs)
    ct4 = header_compact(s, "Продукт у деталях", "4 ключові екрани MVP")
    caps = [
        "Сузір'я контрактів",
        "Kanban + таймер місії",
        "PDF-звіти",
        "Налаштування",
    ]
    y0 = ct4
    for idx, (im, cap) in enumerate(zip(prod_images, caps)):
        col, row = idx % 2, idx // 2
        x = ML + col * (prod_cell_w + prod_gap)
        y = y0 + row * (prod_cell_h + prod_label_h + prod_gap)
        pic(s, im, x, y, prod_cell_w, prod_cell_h)
        caption(s, cap, x + 0.08, y + prod_cell_h + 0.05, prod_cell_w - 0.1)
    footer(s, n, TOTAL)

    # 5 Демо — 3 кроки в ряд
    n += 1
    s = d.slide()
    bg(s, d.prs)
    ct5 = header_compact(s, "Сценарій демонстрації", "demo@freelanceflow.local  ·  demo123")
    y5 = ct5
    demo_items = [
        ("1 · Сузір'я", img_d1),
        ("2 · Політ + Kanban", img_d2),
        ("3 · PDF-звіт", img_d3),
    ]
    x = ML
    for i, (lab, im) in enumerate(demo_items):
        pic(s, im, x, y5, demo_step_w, demo_img_h, border=C_ACCENT)
        caption(s, lab, x + 0.06, y5 + demo_img_h + 0.06, demo_step_w - 0.1, color=C_TEXT)
        x += demo_step_w
        if i < 2:
            arrow_right(s, x + demo_col_gap * 0.2, y5, demo_img_h)
            x += demo_arrow_w + demo_col_gap
    footer(s, n, TOTAL)

    # 6 Стек — settings справа
    n += 1
    s = d.slide()
    bg(s, d.prs)
    header(s, "Технологічний стек", "Next.js 15 · Prisma 5 · SQLite")
    ry = CT
    stack_w = CW - 5.55
    for title, desc, col in [
        ("Frontend", "React 19 · TypeScript · Tailwind 4", C_ACCENT),
        ("Backend", "App Router · Zod · JWT", C_MINT),
        ("Data", "Prisma ORM · SQLite", C_ORANGE),
        ("PDF", "jsPDF 4", C_MUTED),
    ]:
        panel(s, ML, ry, stack_w, 0.98, col)
        t1 = s.shapes.add_textbox(_in(ML + 0.2), _in(ry + 0.12), _in(2.2), _in(0.35))
        t1.text_frame.paragraphs[0].text = title
        t1.text_frame.paragraphs[0].font.size = Pt(15)
        t1.text_frame.paragraphs[0].font.bold = True
        t1.text_frame.paragraphs[0].font.color.rgb = col
        t2 = s.shapes.add_textbox(_in(ML + 2.35), _in(ry + 0.14), _in(stack_w - 2.5), _in(0.35))
        t2.text_frame.paragraphs[0].text = desc
        t2.text_frame.paragraphs[0].font.size = Pt(14)
        t2.text_frame.paragraphs[0].font.color.rgb = C_TEXT
        ry += 1.08
    pic(s, img_stack, ML + stack_w + 0.22, CT, 5.35, CH, border=C_MINT)
    footer(s, n, TOTAL)

    # 7 Команда
    n += 1
    s = d.slide()
    bg(s, d.prs)
    header(s, "Команда та RACI", "2 особи · чіткий поділ ролей")
    cw = (CW - 0.28) / 2
    for i, (name, role, tasks, col) in enumerate(
        [
            ("Роман Звір", "PM / BA / QA", ["WBS · Gantt · Risks", "Документація · UAT", "Change control"], C_ACCENT),
            ("Святослав Мельник", "Tech Lead", ["Next.js · Prisma", "UI · API · PDF", "Розгортання"], C_MINT),
        ]
    ):
        x = ML + i * (cw + 0.28)
        panel(s, x, CT, cw, CH, col)
        nm = s.shapes.add_textbox(_in(x + 0.25), _in(CT + 0.25), _in(cw - 0.4), _in(0.45))
        nm.text_frame.paragraphs[0].text = name
        nm.text_frame.paragraphs[0].font.size = Pt(21)
        nm.text_frame.paragraphs[0].font.bold = True
        nm.text_frame.paragraphs[0].font.color.rgb = C_TEXT
        rl = s.shapes.add_textbox(_in(x + 0.25), _in(CT + 0.72), _in(cw - 0.4), _in(0.3))
        rl.text_frame.paragraphs[0].text = role
        rl.text_frame.paragraphs[0].font.size = Pt(13)
        rl.text_frame.paragraphs[0].font.color.rgb = col
        bullets(s, tasks, x + 0.12, CT + 1.15, cw - 0.24, CH - 1.35, 14)
    footer(s, n, TOTAL)

    # 8 PM + Gantt
    n += 1
    s = d.slide()
    bg(s, d.prs)
    header(s, "Управління проєктом", "23.02 – 20.05.2026 · 12 тижнів")
    bullets(
        s,
        [
            "Charter · Scope · Stakeholders",
            "RACI · WBS · Gantt · Risk Log",
            "Віхи M1–M4 · критичний шлях",
            "R2 закрито: календар → backlog",
        ],
        ML, CT, BULLET_W, CH,
        13,
    )
    pic(s, img_gantt, ML + BULLET_W + 0.32, CT, IMG_SPLIT_W, CH)
    footer(s, n, TOTAL)

    # 9 Ризики + боковий скрін
    n += 1
    s = d.slide()
    bg(s, d.prs)
    header(s, "Ризики та результати", "Усі R1–R4 закрито")
    left_w = CW - 4.35
    rw = (left_w - 0.36) / 4
    for i, (rid, nm, res, col) in enumerate(
        [
            ("R1", "Час", "MVP в термін", C_MINT),
            ("R2", "Scope", "Backlog", C_ORANGE),
            ("R3", "PDF", "PoC OK", C_ACCENT),
            ("R4", "Bus factor", "Git", C_MUTED),
        ]
    ):
        x = ML + i * (rw + 0.12)
        panel(s, x, CT, rw, 1.55, col)
        tb = s.shapes.add_textbox(_in(x + 0.1), _in(CT + 0.12), _in(rw - 0.16), _in(1.3))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.paragraphs[0].text = rid
        tf.paragraphs[0].font.size = Pt(17)
        tf.paragraphs[0].font.bold = True
        tf.paragraphs[0].font.color.rgb = col
        tf.add_paragraph().text = nm
        tf.paragraphs[1].font.size = Pt(11)
        tf.paragraphs[1].font.color.rgb = C_TEXT
        tf.add_paragraph().text = res
        tf.paragraphs[2].font.size = Pt(10)
        tf.paragraphs[2].font.color.rgb = C_MINT
    bullets(
        s,
        [
            "UAT: 5 користувачів — позитивний фідбек",
            "Документація PM + робочий MVP",
            "Готово до захисту РГР · 20.05.2026",
        ],
        ML, CT + 1.72, left_w, CH - 1.85,
        16,
    )
    pic(
        s,
        img_risk_side,
        ML + left_w + 0.2,
        CT + 0.15,
        4.15,
        CH - 0.15,
        border=C_MINT,
    )
    footer(s, n, TOTAL)

    # 10 Фінал — фон на весь слайд
    n += 1
    s = d.slide()
    bg(s, d.prs)
    pic(s, img_close, 0, 0, SW, SH, border=C_MUTED, frame=False)
    ov = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, d.prs.slide_width, d.prs.slide_height)
    ov.fill.solid()
    ov.fill.fore_color.rgb = RGBColor(6, 8, 24)
    ov.fill.transparency = 0.62
    ov.line.fill.background()
    tb = s.shapes.add_textbox(_in(1.2), _in(2.35), _in(SW - 2.4), _in(2.8))
    tf = tb.text_frame
    p = tf.paragraphs[0]
    p.text = "Дякуємо за увагу!"
    p.font.size = Pt(46)
    p.font.bold = True
    p.font.color.rgb = C_TEXT
    p.alignment = PP_ALIGN.CENTER
    p2 = tf.add_paragraph()
    p2.text = "FreelanceFlow — керований ІТ-проєкт"
    p2.font.size = Pt(20)
    p2.font.color.rgb = C_MINT
    p2.alignment = PP_ALIGN.CENTER
    p2.space_before = Pt(16)
    p3 = tf.add_paragraph()
    p3.text = "Питання?"
    p3.font.size = Pt(26)
    p3.font.color.rgb = C_ACCENT
    p3.alignment = PP_ALIGN.CENTER
    p3.space_before = Pt(22)
    footer(s, n, TOTAL)

    saved = d.save(OUT_PPTX)
    print(f"Saved: {saved.name} ({len(d.prs.slides)} slides)")
    errors = validate_pptx(saved)
    if errors:
        print("Validation warnings:")
        for e in errors:
            print(f"  {e}")
    else:
        print("Validation: OK")
    return saved


def export_pdf(pptx_path: Path):
    out = OUT_PDF if pptx_path == OUT_PPTX else pptx_path.with_suffix(".pdf")
    try:
        import comtypes.client

        pp = comtypes.client.CreateObject("PowerPoint.Application")
        pp.Visible = 1
        pres = pp.Presentations.Open(str(pptx_path.resolve()), False, False, False)
        pres.SaveAs(str(out.resolve()), 32)
        pres.Close()
        pp.Quit()
        print(f"Saved: {out.name}")
    except Exception as e:
        print(f"PDF: {e}")
        print("  Export manually: PowerPoint -> Save as PDF")


if __name__ == "__main__":
    path = build()
    export_pdf(path)
