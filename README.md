# 🔌 Подключение к базе данных

## Connection String

**Локально (для разработки):**
```
postgresql://academy:secret@localhost:5432/academy_support
```

**В Docker-сети (из Next.js):**
```
postgresql://academy:secret@db:5432/academy_support
```

**Переменные для `.env`:**
```bash
DATABASE_URL=postgresql://academy:secret@db:5432/academy_support
```

>  Боты (Telegram/Max) **не подключаются к БД напрямую** — только через REST API Next.js.

---

##  Таблицы

| Таблица | Назначение |
|---------|------------|
| `users` | Профили пользователей + привязка к Telegram/Max |
| `auth_tokens` | Временные токены авторизации (живут 5 мин) |
| `rooms` | Аудитории на карте |
| `workstations` | Компьютеры в аудиториях |
| `tickets` | Заявки о неисправностях |
| `ticket_workstations` | Связь M:N (заявка ↔ ПК) |
| `attachments` | Вложения (в БД только путь к файлу) |

---

## 🏷 ENUM типы

```typescript
type UserRole = 'student' | 'teacher' | 'admin';
type TicketStatus = 'new' | 'in_progress' | 'resolved';
type WorkstationStatus = 'ok' | 'warning' | 'broken';
type RoomStatusColor = 'green' | 'yellow' | 'red';
type AuthProvider = 'telegram' | 'max';
type AuthTokenStatus = 'pending' | 'confirmed' | 'expired';
type AttachmentType = 'image' | 'video';
type TicketPriority = 'normal' | 'critical';
```

---

##  Ключевые поля

### `users`
| Поле | Тип | Note |
|------|-----|------|
| id | SERIAL | PK |
| first_name, last_name | VARCHAR(100) | |
| role | user_role | по умолчанию 'student' |
| group_name | VARCHAR(50) | NULL для teacher/admin |
| telegram_id | VARCHAR(50) | UNIQUE |
| max_id | VARCHAR(50) | UNIQUE |

### `auth_tokens`
| Поле | Тип | Note |
|------|-----|------|
| token | VARCHAR(64) | UNIQUE, UUID или 6-значный код |
| user_id | INTEGER | FK → users.id |
| provider | auth_provider | 'telegram' \| 'max' |
| status | auth_token_status | pending → confirmed |
| messenger_user_id | VARCHAR(50) | ID в мессенджере |
| expires_at | TIMESTAMPTZ | Срок жизни 5 минут |

### `rooms`
| Поле | Тип | Note |
|------|-----|------|
| number | VARCHAR(20) | UNIQUE, например "301" |
| floor | INTEGER | |
| svg_coords | JSONB | Полигон для SVG-карты |
| status_color | room_status_color | Пересчитывается вручную |

### `workstations`
| Поле | Тип | Note |
|------|-----|------|
| room_id | INTEGER | FK → rooms.id |
| label | VARCHAR(50) | "PC-01" |
| pos_x, pos_y | DOUBLE PRECISION | Координаты на схеме |
| status | workstation_status | ok/warning/broken |
| specs | JSONB | Характеристики для ИИ |
| qr_token | VARCHAR(64) | UNIQUE, для QR-кода |

### `tickets`
| Поле | Тип | Note |
|------|-----|------|
| author_id | INTEGER | FK → users.id |
| room_id | INTEGER | FK → rooms.id |
| description | TEXT | |
| status | ticket_status | new/in_progress/resolved |
| priority | ticket_priority | normal/critical |
| ai_summary | TEXT | Резюме от ИИ |
| ai_advice_shown | BOOLEAN | Показывали ли совет |
| resolved_at | TIMESTAMPTZ | |

### `attachments`
| Поле | Тип | Note |
|------|-----|------|
| ticket_id | INTEGER | FK → tickets.id |
| file_url | VARCHAR(500) | `/uploads/tickets/105/photo1.jpg` |
| file_type | attachment_type | image/video |
| file_size | INTEGER | В байтах |

>  Сами файлы на диске, в БД только путь. Отдаёт Nginx через `/uploads/`.

---

##  SQL для API endpoints

### `POST /api/auth/init` — создать токен
```sql
INSERT INTO auth_tokens (token, provider, expires_at)
VALUES ($1, $2, NOW() + INTERVAL '5 minutes')
RETURNING id, token, expires_at;
```

### `POST /api/auth/confirm` — подтвердить токен (от бота)
```sql
-- Найти активный токен
SELECT id, user_id FROM auth_tokens
WHERE token = $1 AND status = 'pending' AND expires_at > NOW();

-- Обновить статус
UPDATE auth_tokens
SET status = 'confirmed', messenger_user_id = $2, confirmed_at = NOW()
WHERE token = $1
RETURNING user_id;
```

### `GET /api/rooms` — все аудитории
```sql
SELECT r.*, COUNT(DISTINCT t.id) AS open_tickets_count
FROM rooms r
LEFT JOIN tickets t ON r.id = t.room_id AND t.status != 'resolved'
GROUP BY r.id
ORDER BY r.floor, r.number;
```

### `GET /api/rooms/:id` — аудитория + ПК
```sql
SELECT w.*, COUNT(DISTINCT tw.ticket_id) AS active_tickets
FROM workstations w
LEFT JOIN ticket_workstations tw ON w.id = tw.workstation_id
LEFT JOIN tickets t ON tw.ticket_id = t.id AND t.status != 'resolved'
WHERE w.room_id = $1
GROUP BY w.id
ORDER BY w.pos_y, w.pos_x;
```

### `GET /api/workstations/by-qr/:qr_token` — поиск по QR
```sql
SELECT w.*, r.number AS room_number, r.floor
FROM workstations w JOIN rooms r ON w.room_id = r.id
WHERE w.qr_token = $1;
```

### `POST /api/tickets` — создать заявку (в транзакции!)
```sql
-- 1. Заявка
INSERT INTO tickets (author_id, room_id, description, priority, ai_summary, ai_advice_shown)
VALUES ($1, $2, $3, $4, $5, $6)
RETURNING id;

-- 2. Связь с ПК
INSERT INTO ticket_workstations (ticket_id, workstation_id)
VALUES ($1, $2), ($1, $3);

-- 3. Вложения
INSERT INTO attachments (ticket_id, file_url, file_type, file_size)
VALUES ($1, $2, $3, $4);

-- 4. Обновить статус ПК
UPDATE workstations SET status = 'broken'
WHERE id IN (SELECT workstation_id FROM ticket_workstations WHERE ticket_id = $1);

-- 5. Пересчитать цвет аудитории
UPDATE rooms SET status_color = CASE
  WHEN (SELECT COUNT(*) FROM tickets WHERE room_id = $1 AND status != 'resolved' AND priority = 'critical') >= 3 THEN 'red'
  WHEN (SELECT COUNT(*) FROM tickets WHERE room_id = $1 AND status != 'resolved') > 0 THEN 'yellow'
  ELSE 'green'
END WHERE id = $1;
```

### `PATCH /api/tickets/:id` — сменить статус
```sql
UPDATE tickets
SET status = $1,
    resolved_at = CASE WHEN $1 = 'resolved' THEN NOW() ELSE NULL END
WHERE id = $2;

-- Если resolved — вернуть ПК в 'ok' (если нет других открытых заявок)
UPDATE workstations SET status = 'ok'
WHERE id IN (SELECT workstation_id FROM ticket_workstations WHERE ticket_id = $2)
AND NOT EXISTS (
  SELECT 1 FROM ticket_workstations tw
  JOIN tickets t ON tw.ticket_id = t.id
  WHERE tw.workstation_id = workstations.id AND t.status != 'resolved' AND t.id != $2
);
```

### `POST /api/ai/analyze-ticket` — specs для ИИ
```sql
SELECT w.id, w.label, w.specs, r.number AS room_number
FROM workstations w JOIN rooms r ON w.room_id = r.id
WHERE w.id = ANY($1);  -- массив workstation_ids
```

---

##  Форматы JSON

### `rooms.svg_coords`
```json
{ "points": [[0,0], [200,0], [200,150], [0,150]] }
```



---

## 🧪 Тестовые данные

После запуска БД уже есть:

**Пользователи:**
| id | name | role | telegram_id |
|----|------|------|-------------|
| 1 | Иван Петров | student | 123456789 |
| 2 | Алексей Смирнов | student | 234567890 |
| 3 | Мария Иванова | teacher | 345678901 |
| 4 | Дмитрий Козлов | admin | 456789012 |

**Аудитории:** 301 (3 этаж), 302 (3 этаж), 405 (4 этаж)

**ПК:** 12 штук в аудитории 301 (PC-01 ... PC-12)

**Тестовая заявка:** ticket_id=1, автор=Иван, аудитория=301, ПК=PC-04, описание="Не включается монитор"

---

## 🔍 Индексы (уже созданы)

- `users.telegram_id`, `users.max_id` — UNIQUE
- `auth_tokens.token` — UNIQUE
- `workstations.qr_token` — UNIQUE
- `workstations.specs` — GIN (для JSONB)
- `tickets.room_id`, `tickets.status`, `tickets.created_at`

---

## ⚠️ Важно

1. **Транзакции** при создании заявки — обязательно (5 запросов должны выполниться атомарно)
2. **Цвет аудитории** пересчитывается вручную после каждого изменения заявки
3. **Каскады:** удаление `room` → удаляются `workstations` и `tickets`; удаление `ticket` → удаляются `attachments`

