"""Генерація PNG діаграми Ганта для FreelanceFlow."""
from datetime import datetime, timedelta
from pathlib import Path

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from matplotlib.patches import Patch

OUTPUT = Path(__file__).parent / "Gantt_Chart.png"

# (код WBS, назва, початок, тривалість днів, колір)
TASKS = [
    ("1.1", "Збір вимог та планування", "2026-02-23", 7, "#3b82f6"),
    ("1.2", "UI/UX прототипи та архітектура", "2026-03-02", 7, "#3b82f6"),
    ("1.3", "Моніторинг та контроль", "2026-02-23", 86, "#93c5fd"),
    ("2.1", "Налаштування середовища (GitHub)", "2026-03-09", 3, "#10b981"),
    ("2.2", "Бекенд та база даних", "2026-03-12", 21, "#10b981"),
    ("2.3", "Фронтенд (Kanban, таймер)", "2026-03-12", 21, "#34d399"),
    ("2.4", "Модуль фінансів (PDF)", "2026-04-02", 14, "#059669"),
    ("3.1", "QA, тестування, UAT", "2026-04-16", 7, "#f59e0b"),
    ("3.2", "Виправлення багів", "2026-04-24", 7, "#f59e0b"),
    ("3.3", "Розгортання (реліз)", "2026-05-01", 3, "#d97706"),
    ("3.4", "Резерв: UAT, підготовка до захисту", "2026-05-04", 16, "#fcd34d"),
]

MILESTONE = ("★", "Презентація та захист", "2026-05-20")


def parse_date(s: str) -> datetime:
    return datetime.strptime(s, "%Y-%m-%d")


def main() -> None:
    fig, ax = plt.subplots(figsize=(14, 8))
    y_labels = []
    y_pos = []

    for i, (code, name, start_s, days, color) in enumerate(TASKS):
        start = parse_date(start_s)
        end = start + timedelta(days=days)
        label = f"{code}  {name}"
        y_labels.append(label)
        y_pos.append(i)
        ax.barh(
            i,
            (end - start).days,
            left=mdates.date2num(start),
            height=0.55,
            color=color,
            edgecolor="white",
            linewidth=0.8,
        )

    ms_date = parse_date(MILESTONE[2])
    ax.plot(
        mdates.date2num(ms_date),
        len(TASKS),
        marker="D",
        markersize=10,
        color="#dc2626",
        zorder=5,
    )
    y_labels.append(f"{MILESTONE[0]}  {MILESTONE[1]}")
    y_pos.append(len(TASKS))

    ax.set_yticks(y_pos)
    ax.set_yticklabels(y_labels, fontsize=9)
    ax.invert_yaxis()
    ax.xaxis.set_major_locator(mdates.WeekdayLocator(interval=2))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%d.%m.%Y"))
    ax.set_xlim(parse_date("2026-02-20"), parse_date("2026-05-25"))
    plt.xticks(rotation=35, ha="right")
    ax.set_title(
        'Діаграма Ганта — FreelanceFlow\n'
        "23.02.2026 – 20.05.2026  |  Роман Звір, Святослав Мельник",
        fontsize=13,
        fontweight="bold",
        pad=12,
    )
    ax.grid(axis="x", linestyle="--", alpha=0.35)
    ax.set_axisbelow(True)

    legend = [
        Patch(facecolor="#3b82f6", label="Управління та аналітика"),
        Patch(facecolor="#10b981", label="Розробка"),
        Patch(facecolor="#f59e0b", label="Тестування та реліз"),
        Patch(facecolor="#fcd34d", label="Резерв до захисту"),
    ]
    ax.legend(handles=legend, loc="lower right", fontsize=8)
    plt.tight_layout()
    fig.savefig(OUTPUT, dpi=150, bbox_inches="tight", facecolor="white")
    print("Saved: Gantt_Chart.png")


if __name__ == "__main__":
    main()
