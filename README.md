# FreelanceFlow — РГР «Управління ІТ-проєктами»

Веб-додаток для фрілансерів: **сузір'я контрактів**, Kanban, таймер місій, PDF-звіти.

**Команда:** Роман Звір (PM/BA/QA), Святослав Мельник (Tech Lead) · НУЛП, ПП-37 · керівник Денисюк П.Ю.

## Структура

| Шлях | Опис |
|------|------|
| [`freelanceflow/`](freelanceflow/) | Next.js 15 MVP (Prisma, SQLite) |
| [`Project_Documentation.md`](Project_Documentation.md) | Документація проєкту |
| [`FreelanceFlow_Presentation_FINAL.pptx`](FreelanceFlow_Presentation_FINAL.pptx) | Презентація для захисту |
| [`generate_presentation.py`](generate_presentation.py) | Збірка PPTX/PDF |
| [`capture_screenshots.py`](capture_screenshots.py) | Скріншоти UI (Playwright) |

## Швидкий старт

```bash
cd freelanceflow
cp .env.example .env
npm install
npx prisma db push
npm run db:seed
npm run dev
```

Демо: `demo@freelanceflow.local` / `demo123`

## Презентація

```powershell
.\.venv\Scripts\python.exe capture_screenshots.py
.\.venv\Scripts\python.exe generate_presentation.py
```

Деталі: [`PRESENTATION.md`](PRESENTATION.md)
