# -*- coding: utf-8 -*-
"""
Генерація діаграм для Project_Documentation (версія 3.0).
Запуск: .venv\\Scripts\\python.exe generate_diagrams.py
"""
from datetime import datetime
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

ROOT = Path(__file__).parent
DPI = 200

# Корпоративна палітра FreelanceFlow (космічна тема)
C = {
    "mgmt": "#4f46e5",
    "mgmt_light": "#a5b4fc",
    "dev": "#059669",
    "dev_light": "#6ee7b7",
    "qa": "#d97706",
    "qa_light": "#fdba74",
    "reserve": "#eab308",
    "critical": "#dc2626",
    "text": "#0f172a",
    "muted": "#64748b",
    "bg": "#f8fafc",
    "white": "#ffffff",
}


def setup():
    plt.rcParams.update(
        {
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.titlesize": 12,
            "axes.titleweight": "bold",
            "figure.facecolor": C["white"],
        }
    )


def save(fig, name: str):
    path = ROOT / name
    fig.savefig(path, dpi=DPI, bbox_inches="tight", facecolor=C["white"], edgecolor="none")
    plt.close(fig)
    print(f"  OK {path.name}")


def footer(ax, text: str):
    ax.text(
        0.5,
        -0.06,
        text,
        transform=ax.transAxes,
        ha="center",
        fontsize=8,
        color=C["muted"],
        style="italic",
    )


def gantt():
    tasks = [
        ("1.1", "Збір вимог, Charter, Scope", "2026-02-23", 7, C["mgmt"], False),
        ("1.2", "UI/UX, архітектура, ER-модель", "2026-03-02", 7, C["mgmt"], False),
        ("1.3", "Моніторинг (Risk Log, Gantt)", "2026-02-23", 86, C["mgmt_light"], False),
        ("2.1", "Середовище: GitHub, Next.js, Prisma", "2026-03-09", 3, C["dev"], False),
        ("2.2", "API, БД, аутентифікація", "2026-03-12", 21, C["dev"], True),
        ("2.3", "Сузір'я, Kanban, таймер", "2026-03-12", 21, C["dev_light"], False),
        ("2.4", "Модуль PDF-звітів (jsPDF)", "2026-04-02", 14, C["dev"], True),
        ("3.1", "QA, тест-кейси, UAT (5 корист.)", "2026-04-16", 7, C["qa"], True),
        ("3.2", "Виправлення дефектів", "2026-04-24", 7, C["qa_light"], True),
        ("3.3", "Розгортання (production)", "2026-04-30", 3, C["qa"], True),
        ("3.4", "Резерв: стабілізація, захист", "2026-05-04", 16, C["reserve"], True),
    ]
    milestones = [
        ("M1", "Документація v1", "2026-03-09"),
        ("M2", "MVP core", "2026-04-02"),
        ("M3", "Реліз", "2026-05-03"),
        ("M4", "Захист РГР", "2026-05-20"),
    ]

    fig, ax = plt.subplots(figsize=(14, 7.5))
    ax.set_facecolor(C["bg"])

    for i, (code, name, start_s, days, color, on_cp) in enumerate(tasks):
        start = datetime.strptime(start_s, "%Y-%m-%d")
        edge = C["critical"] if on_cp else "#334155"
        lw = 2.0 if on_cp else 0.6
        ax.barh(
            i,
            days,
            left=mdates.date2num(start),
            height=0.62,
            color=color,
            edgecolor=edge,
            linewidth=lw,
            alpha=0.95 if on_cp else 0.85,
        )
        ax.text(
            mdates.date2num(start) + 0.4,
            i,
            code,
            va="center",
            fontsize=8,
            color="white" if color != C["reserve"] else C["text"],
            fontweight="bold",
        )

    y = len(tasks) + 0.5
    for mid, label, ds in milestones:
        d = datetime.strptime(ds, "%Y-%m-%d")
        x = mdates.date2num(d)
        ax.axvline(x, color=C["critical"], linestyle="--", alpha=0.55, linewidth=1.2, zorder=1)
        ax.plot(x, y, "D", color=C["critical"], markersize=10, zorder=5)
        ax.text(
            x,
            y + 0.55,
            f"{mid}\n{label}\n{d.strftime('%d.%m')}",
            fontsize=7,
            ha="center",
            color=C["critical"],
            fontweight="bold",
        )

    labels = [f"{c}  {n}" for c, n, *_ in tasks]
    ax.set_yticks(range(len(tasks)))
    ax.set_yticklabels(labels, fontsize=9)
    ax.invert_yaxis()
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m"))
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=1))
    ax.set_xlim(mdates.date2num(datetime(2026, 2, 18)), mdates.date2num(datetime(2026, 5, 24)))
    ax.set_title(
        "Рис. 1. Діаграма Ганта — FreelanceFlow (23.02.2026 – 20.05.2026)\n"
        "Червона обводка — критичний шлях · Паралельно: 2.2 (бекенд) і 2.3 (фронтенд)",
        pad=16,
    )
    ax.grid(axis="x", alpha=0.35, linestyle="-", linewidth=0.5)
    ax.set_xlabel("Календар (2026)", fontsize=10)

    legend = [
        mpatches.Patch(color=C["mgmt"], label="1. Управління"),
        mpatches.Patch(color=C["dev"], label="2. Розробка"),
        mpatches.Patch(color=C["qa"], label="3. QA та реліз"),
        mpatches.Patch(edgecolor=C["critical"], facecolor="none", linewidth=2, label="Критичний шлях"),
        mpatches.Patch(color=C["reserve"], label="Резерв / захист"),
    ]
    ax.legend(handles=legend, loc="lower right", fontsize=9, framealpha=0.95)
    plt.xticks(rotation=35, ha="right")
    footer(ax, "Джерело: WBS (розд. 6), Task Assignment Plan (розд. 7). Критичний шлях: 1.1→1.2→2.1→2.2→2.4→3.1→3.2→3.3→3.4→M4")
    save(fig, "Gantt_Chart.png")


def wbs_tree():
    fig, ax = plt.subplots(figsize=(14, 10))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 11)
    ax.axis("off")
    ax.set_facecolor(C["white"])

    def box(x, y, w, h, text, color, fs=8):
        p = FancyBboxPatch(
            (x, y),
            w,
            h,
            boxstyle="round,pad=0.03,rounding_size=0.08",
            facecolor=color,
            edgecolor="#334155",
            linewidth=1.3,
        )
        ax.add_patch(p)
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, linespacing=1.25)

    box(5.2, 9.6, 3.6, 0.85, "FreelanceFlow\n(корінь WBS)", "#e0e7ff", fs=10)

    branches = [
        (0.4, 7.5, "1. Управління\nта аналітика", "#c7d2fe", [
            ("1.1", "Вимоги, Charter,\nScope, Stakeholders"),
            ("1.2", "UI/UX, архітектура,\nER (Prisma)"),
            ("1.3", "Моніторинг,\nRisk Log, Gantt"),
        ]),
        (5.0, 7.5, "2. Розробка\nПЗ", "#a7f3d0", [
            ("2.1", "DevOps:\nGit, Next.js"),
            ("2.2", "Backend:\nAPI, Auth, БД"),
            ("2.3", "Frontend:\nСузір'я, Kanban"),
            ("2.4", "PDF-звіти\n(jsPDF)"),
        ]),
        (9.6, 7.5, "3. Тестування\nта реліз", "#fde68a", [
            ("3.1", "QA, UAT\n(5 осіб)"),
            ("3.2", "Виправлення\nдефектів"),
            ("3.3", "Deploy\n(Vercel)"),
            ("3.4", "Захист\nРГР"),
        ]),
    ]

    for x, y, title, color, children in branches:
        box(x, y, 3.2, 1.0, title, color, fs=9)
        ax.plot([7, x + 1.6], [9.6, y + 1.0], color="#475569", linewidth=1.2)
        for j, (code, ch) in enumerate(children):
            cy = y - 1.15 - j * 0.95
            box(x + 0.25, cy, 2.7, 0.75, f"{code}\n{ch}", "#f8fafc", fs=7.5)
            ax.plot([x + 1.6, x + 1.6], [y, cy + 0.75], color="#94a3b8", linewidth=0.9)

    ax.set_title(
        "Рис. 2. Ієрархічна структура робіт (WBS) — декомпозиція 100 % обсягу In-Scope",
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )
    footer(ax, "Правило 100 %: сума work packages покриває весь затверджений scope (розд. 2.2)")
    save(fig, "WBS_Diagram.png")


def risk_matrix():
    import numpy as np

    fig, ax = plt.subplots(figsize=(9, 7))
    risk_labels = [["R4\n(4)", "", ""], ["", "R2\n(6)", "R1\n(9)"], ["", "R3\n(4)", ""], ["", "", ""]]
    impact_labels = ["Критичний (4)", "Високий (3)", "Середній (2)", "Низький (1)"]
    prob_labels = ["Низька (1)", "Середня (2)", "Висока (3)"]
    data = np.array([[4, 0, 0], [0, 6, 9], [0, 4, 0], [0, 0, 0]])

    # Зони ризику (фон)
    zone_colors = {0: "#dcfce7", 4: "#fef9c3", 7: "#fee2e2"}
    for i in range(4):
        for j in range(3):
            val = (4 - i) * (j + 1) if data[i, j] == 0 else int(data[i, j])
            if data[i, j] > 0:
                val = int(data[i, j])
            else:
                val = (4 - i) * (j + 1)
            if val >= 7:
                zc = zone_colors[7]
            elif val >= 4:
                zc = zone_colors[4]
            else:
                zc = zone_colors[0]
            ax.add_patch(Rectangle((j - 0.5, i - 0.5), 1, 1, facecolor=zc, edgecolor="#cbd5e1", linewidth=0.8))

    for i in range(4):
        for j in range(3):
            if risk_labels[i][j]:
                ax.text(
                    j,
                    i,
                    risk_labels[i][j],
                    ha="center",
                    va="center",
                    fontsize=11,
                    fontweight="bold",
                    color=C["text"],
                )
            elif data[i, j] > 0:
                ax.text(j, i, str(int(data[i, j])), ha="center", va="center", fontsize=10, color=C["muted"])
            else:
                ax.text(j, i, "—", ha="center", va="center", fontsize=14, color="#cbd5e1")

    ax.set_xticks([0, 1, 2])
    ax.set_xticklabels(prob_labels, fontsize=10)
    ax.set_yticks([0, 1, 2, 3])
    ax.set_yticklabels(impact_labels, fontsize=10)
    ax.set_xlabel("Ймовірність (P)", fontsize=11, labelpad=8)
    ax.set_ylabel("Вплив (I)", fontsize=11, labelpad=8)
    ax.set_title(
        "Рис. 3. Матриця ризиків (P × I)\n"
        "Зелений: 1–3 · Жовтий: 4–6 · Червоний: 7–9",
        pad=14,
    )
    ax.set_xlim(-0.5, 2.5)
    ax.set_ylim(3.5, -0.5)

    leg = [
        mpatches.Patch(color=zone_colors[0], label="Низький (1–3)"),
        mpatches.Patch(color=zone_colors[4], label="Середній (4–6)"),
        mpatches.Patch(color=zone_colors[7], label="Високий (7–9)"),
    ]
    ax.legend(handles=leg, loc="upper left", bbox_to_anchor=(1.02, 1), fontsize=9)
    footer(ax, "R1: нестача часу · R2: scope creep · R3: deploy/PDF · R4: bus factor (розд. 4.2)")
    fig.tight_layout()
    save(fig, "Risk_Matrix_Chart.png")


def stakeholder_matrix():
    fig, ax = plt.subplots(figsize=(9, 8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")

    # Сітка 2x2
    quads = [
        (0.5, 5.2, 4.2, 4.2, "#fef3c7", "Keep Satisfied\n(Задовольняти)", ["ST5\nVercel / GitHub"]),
        (5.3, 5.2, 4.2, 4.2, "#fecaca", "Manage Closely\n(Уважно керувати)", ["ST1 Викладач", "ST2 PM", "ST3 Tech Lead"]),
        (0.5, 0.5, 4.2, 4.2, "#f1f5f9", "Monitor\n(Моніторити)", ["—"]),
        (5.3, 0.5, 4.2, 4.2, "#dbeafe", "Keep Informed\n(Інформувати)", ["ST4 Фрілансери", "ST6 Однокурсники"]),
    ]
    for x, y, w, h, color, title, items in quads:
        ax.add_patch(
            FancyBboxPatch(
                (x, y), w, h, boxstyle="round,pad=0.02", facecolor=color, edgecolor="#64748b", linewidth=1.5
            )
        )
        ax.text(x + w / 2, y + h - 0.55, title, ha="center", fontsize=10, fontweight="bold")
        for k, it in enumerate(items):
            ax.text(x + w / 2, y + h - 1.4 - k * 0.55, it, ha="center", fontsize=9)

    ax.text(5, 9.7, "ВИСОКИЙ ВПЛИВ", ha="center", fontsize=11, fontweight="bold", color=C["text"])
    ax.text(5, 0.15, "НИЗЬКИЙ ВПЛИВ", ha="center", fontsize=11, fontweight="bold", color=C["text"])
    ax.text(0.15, 5, "НИЗЬКА\nЗАЦІКАВЛЕНІСТЬ", ha="center", fontsize=9, rotation=90, va="center")
    ax.text(9.85, 5, "ВИСОКА\nЗАЦІКАВЛЕНІСТЬ", ha="center", fontsize=9, rotation=90, va="center")

    ax.annotate("", xy=(9.5, 5), xytext=(0.5, 5), arrowprops=dict(arrowstyle="->", color=C["muted"], lw=1.5))
    ax.annotate("", xy=(5, 9.2), xytext=(5, 0.8), arrowprops=dict(arrowstyle="->", color=C["muted"], lw=1.5))

    ax.set_title(
        "Рис. 4. Матриця зацікавлених сторін (Power / Interest Grid)",
        fontsize=13,
        fontweight="bold",
        y=0.98,
    )
    footer(ax, "Модель Mendelow · Деталі — розд. 3 (Stakeholder Register)")
    save(fig, "Stakeholder_Matrix.png")


def architecture():
    fig, ax = plt.subplots(figsize=(13, 9))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 10)
    ax.axis("off")

    layers = [
        (1.5, 8.2, 10, 0.95, "Рівень представлення (UI)\nConstellationDashboard · KanbanBoard · TimerBar · /dashboard/*", "#dbeafe"),
        (1.5, 6.9, 10, 0.95, "Рівень застосунку (Next.js 15 App Router)\nServer Components + Client Components · Middleware (auth)", "#bfdbfe"),
        (1.5, 5.2, 10, 1.15, "API Route Handlers\n/auth · /clients · /tasks · /timer · /stats · /invoices · /user", "#93c5fd"),
        (1.5, 3.5, 10, 0.95, "Доменна логіка\nlib/auth.ts · lib/constellation.ts · lib/pdf.ts · Zod validation", "#60a5fa"),
        (1.5, 1.8, 10, 0.95, "Рівень даних — Prisma ORM → SQLite\nUser · Client · Task · TimeEntry · ActiveTimer · Invoice", "#3b82f6"),
    ]
    for x, y, w, h, text, color in layers:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02", facecolor=color, edgecolor="#1e40af", lw=1.2))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=9, color=C["text"])

    for y1, y2 in [(8.2, 7.85), (6.9, 6.35), (5.2, 4.45), (3.5, 2.75)]:
        ax.add_patch(FancyArrowPatch((6.5, y1), (6.5, y2), arrowstyle="->", mutation_scale=14, color="#475569", lw=1.5))

    # Бічні нотатки
    ax.text(
        0.3,
        5.5,
        "Клієнт\n(браузер)",
        fontsize=9,
        ha="center",
        bbox=dict(boxstyle="round", facecolor="#f1f5f9", edgecolor="#94a3b8"),
    )
    ax.text(
        12.0,
        5.5,
        "JWT\ncookie",
        fontsize=9,
        ha="center",
        bbox=dict(boxstyle="round", facecolor="#fef3c7", edgecolor="#d97706"),
    )

    ax.set_title("Рис. 5. Архітектура системи FreelanceFlow (багатошарова модель)", fontsize=13, fontweight="bold", y=0.98)
    footer(ax, "Full-stack monolith · Один репозиторій · Деплой: Vercel або локально (npm run dev)")
    save(fig, "Architecture_Diagram.png")


def er_diagram():
    fig, ax = plt.subplots(figsize=(13, 8))
    ax.set_xlim(0, 13)
    ax.set_ylim(0, 9)
    ax.axis("off")

    entities = [
        (0.5, 6.5, "User", ["id PK", "email UK", "passwordHash", "hourlyRate"]),
        (4.5, 6.5, "Client", ["id PK", "userId FK", "name", "color", "tagline"]),
        (8.5, 6.5, "Task", ["id PK", "clientId FK", "title", "status"]),
        (0.5, 3.0, "TimeEntry", ["id PK", "taskId FK", "startedAt", "endedAt", "durationMinutes"]),
        (4.5, 3.0, "ActiveTimer", ["id PK", "userId FK UK", "taskId FK UK"]),
        (8.5, 3.0, "Invoice", ["id PK", "userId FK", "clientId FK", "totalAmount", "lineItems"]),
    ]

    for x, y, name, fields in entities:
        h = 0.35 + len(fields) * 0.32
        ax.add_patch(FancyBboxPatch((x, y), 3.2, h, boxstyle="round", facecolor="#eff6ff", edgecolor="#1e40af", lw=1.2))
        ax.add_patch(Rectangle((x, y + h - 0.45), 3.2, 0.45, facecolor="#3b82f6", edgecolor="#1e40af"))
        ax.text(x + 1.6, y + h - 0.22, name, ha="center", va="center", fontsize=10, fontweight="bold", color="white")
        for i, f in enumerate(fields):
            ax.text(x + 0.15, y + h - 0.65 - i * 0.32, f, fontsize=8, family="monospace")

    # Зв'язки (спрощено)
    relations = [
        ((2.1, 6.5), (4.5, 7.0), "1 : N"),
        ((6.1, 6.5), (8.5, 7.0), "1 : N"),
        ((6.1, 6.5), (2.1, 3.8), "1 : N"),
        ((2.1, 6.5), (6.1, 3.5), "1 : 0..1"),
        ((2.1, 6.5), (10.1, 3.5), "1 : N"),
        ((6.1, 6.5), (10.1, 3.8), "1 : N"),
    ]
    for (x1, y1), (x2, y2), label in relations:
        ax.annotate(
            "",
            xy=(x2, y2),
            xytext=(x1, y1),
            arrowprops=dict(arrowstyle="-|>", color="#64748b", lw=1.0, connectionstyle="arc3,rad=0.1"),
        )

    ax.set_title("Рис. 6. ER-модель даних (Prisma / SQLite)", fontsize=13, fontweight="bold", y=0.97)
    footer(ax, "Джерело: freelanceflow/prisma/schema.prisma")
    save(fig, "ER_Diagram.png")


def lifecycle():
    fig, ax = plt.subplots(figsize=(14, 4))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 4)
    ax.axis("off")

    phases = [
        ("Ініціація", "23.02–01.03", C["mgmt"], "Charter, Scope"),
        ("Планування", "02.03–11.03", C["mgmt"], "WBS, Gantt, RACI, Risk"),
        ("Виконання", "12.03–15.04", C["dev"], "MVP розробка"),
        ("Моніторинг", "23.02–19.05", C["mgmt_light"], "Risk Log (паралельно)"),
        ("Тестування", "16.04–29.04", C["qa"], "QA, UAT, bugs"),
        ("Закриття", "30.04–20.05", C["reserve"], "Deploy, захист"),
    ]
    w = 2.1
    for i, (name, dates, color, deliverable) in enumerate(phases):
        x = 0.3 + i * (w + 0.15)
        ax.add_patch(FancyBboxPatch((x, 1.2), w, 2.0, boxstyle="round", facecolor=color, edgecolor="#334155", alpha=0.9))
        ax.text(x + w / 2, 2.55, name, ha="center", fontsize=10, fontweight="bold", color="white" if color != C["reserve"] else C["text"])
        ax.text(x + w / 2, 2.05, dates, ha="center", fontsize=8, color="white" if color not in (C["reserve"], C["mgmt_light"]) else C["text"])
        ax.text(x + w / 2, 1.55, deliverable, ha="center", fontsize=7, color="white" if color not in (C["reserve"], C["mgmt_light"]) else C["text"], wrap=True)
        if i < len(phases) - 1:
            ax.annotate("", xy=(x + w + 0.12, 2.2), xytext=(x + w, 2.2), arrowprops=dict(arrowstyle="->", lw=2, color="#475569"))

    ax.set_title("Рис. 7. Життєвий цикл проєкту FreelanceFlow (фази PMBOK)", fontsize=13, fontweight="bold", y=0.95)
    footer(ax, "Моніторинг і контроль (1.3) перетинає всі фази — пакет WBS 1.3")
    save(fig, "Lifecycle_Phases.png")


if __name__ == "__main__":
    setup()
    print("Generating diagrams (DPI=%d)..." % DPI)
    gantt()
    wbs_tree()
    risk_matrix()
    stakeholder_matrix()
    architecture()
    er_diagram()
    lifecycle()
    print("Done.")
