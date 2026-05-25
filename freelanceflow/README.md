# FreelanceFlow

**Пульс фріланс-практики** — не черговий таск-трекер. Flow Score, тижневий пульс, DNA клієнтів, Kanban, Flow Session, PDF-рахунки.

**Команда:** Роман Звір, Святослав Мельник · курс «Управління ІТ-проєктами», НУЛП.

## Унікальні фічі (для презентації)

- **Flow Score (0–100)** — власна метрика продуктивності;
- **Тижневий пульс** — графік годин по днях;
- **DNA клієнта** — колір + слоган (ніша проєкту);
- **Flow Session** — фокус-таймер на завданні;
- Kanban + PDF-рахунок (jsPDF).

Демо: `demo@freelanceflow.local` / `demo123` після `npm run db:seed`.

## Стек

| Шар | Технологія |
|-----|------------|
| Frontend | Next.js 15, React 19, TypeScript |
| Backend | Next.js Route Handlers |
| БД | SQLite + Prisma ORM |
| Auth | JWT у httpOnly cookie (jose + bcrypt) |
| PDF | jsPDF |

## Запуск локально

```bash
cd freelanceflow
cp .env.example .env
npm install
npx prisma db push
npm run dev
```

Відкрити [http://localhost:3000](http://localhost:3000).

## Структура репозиторію

```
freelanceflow/
  prisma/schema.prisma   # модель даних
  src/app/               # сторінки та API
  src/components/        # UI, Kanban, таймер
  src/lib/               # prisma, auth, pdf
```

## Деплой

Рекомендовано: [Vercel](https://vercel.com) + зовнішня БД (Turso/PostgreSQL) для production. Для демо достатньо локального `npm run dev` або `npm run build && npm start`.

Проєктна документація (PM): `../Project_Documentation.md`.
