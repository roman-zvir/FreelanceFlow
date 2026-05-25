# FreelanceFlow — презентація (7–10 хв)

## Файли

| Формат | Файл |
| :--- | :--- |
| PowerPoint | `FreelanceFlow_Presentation_FINAL.pptx` |
| PDF | `FreelanceFlow_Presentation_FINAL.pdf` |

## Повний цикл

```powershell
cd "c:\Users\RomanZvir\Documents\нулп2\РГР"

.\.venv\Scripts\python.exe -m pip install python-pptx pillow playwright comtypes -q
.\.venv\Scripts\playwright.exe install chromium

.\.venv\Scripts\python.exe capture_screenshots.py
.\.venv\Scripts\python.exe generate_presentation.py
```

- Скріншоти: `presentation_assets/` (`01_login` — **до** входу, окремий browser context)
- Обробка: `presentation_assets/processed/` (cover для широких слотів, contain для login)
- Макет: `presentation/layout.py`
- Демо: `demo@freelanceflow.local` / `demo123`

## Слайди (10)

| # | Зміст |
|---|--------|
| 1 | Титул — hero constellation |
| 2 | Проблема + **login** |
| 3 | Рішення + dashboard |
| 4 | Продукт **2×2** (4 різні екрани) |
| 5 | Демо **3 кроки в ряд** + стрілки |
| 6 | Стек + **settings** |
| 7 | Команда RACI |
| 8 | PM + Gantt |
| 9 | Ризики + боковий скрін |
| 10 | Фінал |

## Перевірка пропорцій

```powershell
.\.venv\Scripts\python.exe -c "
from pptx import Presentation
from presentation.layout import validate_pptx
from pathlib import Path
p = Path('FreelanceFlow_Presentation_FINAL.pptx')
errs = validate_pptx(p)
print('OK' if not errs else '\n'.join(errs))
"
```

## PDF

Скрипт експортує через PowerPoint COM (`comtypes`). Якщо помилка — **Файл → Зберегти як → PDF** у PowerPoint.
