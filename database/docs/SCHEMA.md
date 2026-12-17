# Схема базы данных

## Таблицы

### `users`
Профили пользователей и привязка к мессенджерам.

| Поле | Тип | Описание |
|------|-----|----------|
| id | SERIAL | Первичный ключ |
| first_name | VARCHAR(100) | Имя |
| last_name | VARCHAR(100) | Фамилия |
| role | user_role | Роль: student, teacher, admin |
| group_name | VARCHAR(50) | Учебная группа (NULL для преподавателей) |
| telegram_id | VARCHAR(50) | ID в Telegram (UNIQUE) |
| max_id | VARCHAR(50) | ID в Max (UNIQUE) |
| created_at | TIMESTAMP | Дата создания |
| updated_at | TIMESTAMP | Дата обновления |

### `auth_tokens`
Временные токены для авторизации через ботов (живут 5 минут).

| Поле | Тип | Описание |
|------|-----|----------|
| id | SERIAL | Первичный ключ |
| token | VARCHAR(64) | UUID или 6-значный код (UNIQUE) |
| user_id | INTEGER | Ссылка на users.id |
| provider | auth_provider | telegram или max |
| status | auth_token_status | pending, confirmed, expired |
| messenger_user_id | VARCHAR(50) | ID пользователя в мессенджере |
| expires_at | TIMESTAMP | Срок действия |
| confirmed_at | TIMESTAMP | Время подтверждения |
| created_at | TIMESTAMP | Дата создания |

### `rooms`
Аудитории на карте академии.

| Поле | Тип | Описание |
|------|-----|----------|
| id | SERIAL | Первичный ключ |
| number | VARCHAR(20) | Номер аудитории (UNIQUE) |
| floor | INTEGER | Этаж |
| svg_coords | JSONB | Координаты полигона для SVG |
| status_color | room_status_color | green, yellow, red |
| created_at | TIMESTAMP | Дата создания |
| updated_at | TIMESTAMP | Дата обновления |

**Формат svg_coords:**
```json
{
  "points": [[0,0], [200,0], [200,150], [0,150]]
}
```

### `workstations`
Компьютеры на схеме аудитории.

| Поле | Тип | Описание |
|------|-----|----------|
| id | SERIAL | Первичный ключ |
| room_id | INTEGER | Ссылка на rooms.id |
| label | VARCHAR(50) | Название (например, "PC-01") |
| pos_x | DOUBLE PRECISION | Координата X на схеме |
| pos_y | DOUBLE PRECISION | Координата Y на схеме |
| status | workstation_status | ok, warning, broken |
| specs | JSONB | Характеристики для ИИ |
| qr_token | VARCHAR(64) | Токен для QR-кода (UNIQUE) |
| created_at | TIMESTAMP | Дата создания |
| updated_at | TIMESTAMP | Дата обновления |

**Формат specs:**
```json
{
  "os": "Windows 11 Pro",
  "cpu": "Intel Core i5-10400",
  "ram": "16GB DDR4",
  "disks": ["C: 256GB SSD", "D: 500GB HDD"],
  "monitor": "Dell P2422H",
  "software": ["VS Code", "Chrome", "Visual Studio 2022"]
}
```

### `tickets`
Заявки о неисправностях.

| Поле | Тип | Описание |
|------|-----|----------|
| id | SERIAL | Первичный ключ |
| author_id | INTEGER | Ссылка на users.id |
| room_id | INTEGER | Ссылка на rooms.id |
| description | TEXT | Описание проблемы |
| status | ticket_status | new, in_progress, resolved |
| priority | ticket_priority | normal, critical |
| ai_summary | TEXT | Техническое резюме от ИИ |
| ai_advice_shown | BOOLEAN | Показывали ли совет ИИ |
| resolved_at | TIMESTAMP | Время решения |
| created_at | TIMESTAMP | Дата создания |
| updated_at | TIMESTAMP | Дата обновления |

### `ticket_workstations`
Связь "многие-ко-многим" между заявками и ПК.

| Поле | Тип | Описание |
|------|-----|----------|
| ticket_id | INTEGER | Ссылка на tickets.id |
| workstation_id | INTEGER | Ссылка на workstations.id |

### `attachments`
Вложения к заявкам (фото/видео).

| Поле | Тип | Описание |
|------|-----|----------|
| id | SERIAL | Первичный ключ |
| ticket_id | INTEGER | Ссылка на tickets.id |
| file_url | VARCHAR(500) | Путь к файлу (например, /uploads/tickets/105/photo1.jpg) |
| file_type | attachment_type | image или video |
| file_size | INTEGER | Размер в байтах |
| created_at | TIMESTAMP | Дата создания |

**Важно:** Сами файлы хранятся на диске сервера, в БД только путь.

## Индексы

Оптимизированы для следующих запросов:
- `users.telegram_id` — поиск пользователя по Telegram ID
- `users.max_id` — поиск пользователя по Max ID
- `auth_tokens.token` — поиск токена авторизации
- `auth_tokens.expires_at` — очистка протухших токенов
- `workstations.room_id` — получение всех ПК в аудитории
- `workstations.qr_token` — поиск ПК по QR-коду
- `workstations.specs` — полнотекстовый поиск по характеристикам (GIN)
- `tickets.room_id` — получение всех заявок в аудитории
- `tickets.status` — фильтрация по статусу
- `tickets.created_at` — сортировка по дате

## Связи

```
users (1) ──< (N) tickets
users (1) ──< (N) auth_tokens

rooms (1) ──< (N) workstations
rooms (1) ──< (N) tickets

tickets (M) ──< (N) workstations  [через ticket_workstations]
tickets (1) ──< (N) attachments
```

## Каскадные удаления

- При удалении `room` удаляются все `workstations` и `tickets` в этой аудитории
- При удалении `user` удаляются все его `tickets`
- При удалении `ticket` удаляются все связанные `ticket_workstations` и `attachments`