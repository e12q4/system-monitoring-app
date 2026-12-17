-- Дополнительные индексы для оптимизации запросов
-- (критерий приёмки: индексы на telegram_id, max_id, room_id, status)

-- Уникальные индексы для мессенджер-ID (с учетом NULL значений)
CREATE UNIQUE INDEX idx_users_telegram_id ON users(telegram_id) WHERE telegram_id IS NOT NULL;
CREATE UNIQUE INDEX idx_users_max_id ON users(max_id) WHERE max_id IS NOT NULL;

-- Составной индекс для быстрого поиска открытых заявок по аудитории
CREATE INDEX idx_tickets_room_status ON tickets(room_id, status) WHERE status != 'resolved';

-- Индекс для быстрого поиска токенов по статусу и сроку действия
CREATE INDEX idx_auth_tokens_pending ON auth_tokens(status, expires_at) WHERE status = 'pending';