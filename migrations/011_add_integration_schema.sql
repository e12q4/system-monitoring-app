-- 011_add_integration_schema.sql
-- Расширение схемы под контракт Repository проекта academy-support-web (участник №2)

BEGIN;

-- ─── 1. users: username-ы мессенджеров и группа ───
ALTER TABLE users ADD COLUMN IF NOT EXISTS username          VARCHAR(128);
ALTER TABLE users ADD COLUMN IF NOT EXISTS telegram_username VARCHAR(128);
ALTER TABLE users ADD COLUMN IF NOT EXISTS max_username      VARCHAR(128);
ALTER TABLE users ADD COLUMN IF NOT EXISTS group_name        VARCHAR(64);

-- ─── 2. auth_tokens: 6-значный код, назначение, привязка ───
ALTER TABLE auth_tokens ADD COLUMN IF NOT EXISTS code         VARCHAR(6);
ALTER TABLE auth_tokens ADD COLUMN IF NOT EXISTS purpose      VARCHAR(10) NOT NULL DEFAULT 'login'
    CHECK (purpose IN ('login', 'link'));
ALTER TABLE auth_tokens ADD COLUMN IF NOT EXISTS link_user_id INTEGER
    REFERENCES users(id) ON DELETE SET NULL;
CREATE INDEX IF NOT EXISTS idx_auth_tokens_code    ON auth_tokens(code);
CREATE INDEX IF NOT EXISTS idx_auth_tokens_purpose ON auth_tokens(purpose);

-- ─── 3. rooms: фирменные поля и персональные пороги ───
ALTER TABLE rooms ADD COLUMN IF NOT EXISTS title          VARCHAR(64) NOT NULL DEFAULT '';
ALTER TABLE rooms ADD COLUMN IF NOT EXISTS icon           VARCHAR(20) NOT NULL DEFAULT 'code'
    CHECK (icon IN ('code', 'terminal', 'network', 'cpu'));
ALTER TABLE rooms ADD COLUMN IF NOT EXISTS specs_profile  VARCHAR(20) NOT NULL DEFAULT 'informatics'
    CHECK (specs_profile IN ('informatics', 'programming', 'networks', 'robotics'));
ALTER TABLE rooms ADD COLUMN IF NOT EXISTS brand_color_1  VARCHAR(9) NOT NULL DEFAULT '#3B82F6';
ALTER TABLE rooms ADD COLUMN IF NOT EXISTS brand_color_2  VARCHAR(9);
ALTER TABLE rooms ADD COLUMN IF NOT EXISTS yellow_threshold INTEGER;
ALTER TABLE rooms ADD COLUMN IF NOT EXISTS red_threshold    INTEGER;
UPDATE rooms SET title = 'Аудитория ' || number WHERE title = '';

-- ─── 4. workstations: ручной статус, api_url, уникальный label ───
ALTER TABLE workstations ADD COLUMN IF NOT EXISTS manual_status workstation_status;
ALTER TABLE workstations ADD COLUMN IF NOT EXISTS api_url       VARCHAR(255);
CREATE UNIQUE INDEX IF NOT EXISTS uq_workstations_room_label
    ON workstations(room_id, label);

-- ─── 5. attachments: имя и MIME ───
ALTER TABLE attachments ADD COLUMN IF NOT EXISTS file_name VARCHAR(255);
ALTER TABLE attachments ADD COLUMN IF NOT EXISTS mime_type VARCHAR(128);
ALTER TABLE attachments RENAME COLUMN file_size TO size_bytes;  -- если колонка называлась иначе

-- ─── 6. ticket_events: история статусов и комментарии ───
CREATE TABLE IF NOT EXISTS ticket_events (
    id          SERIAL PRIMARY KEY,
    ticket_id   INTEGER NOT NULL REFERENCES tickets(id) ON DELETE CASCADE,
    type        VARCHAR(20) NOT NULL CHECK (type IN ('created', 'status_changed')),
    from_status VARCHAR(20),
    to_status   VARCHAR(20),
    comment     TEXT,
    actor_id    INTEGER REFERENCES users(id) ON DELETE SET NULL,
    actor_name  VARCHAR(128) NOT NULL,
    actor_role  VARCHAR(20) NOT NULL,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS idx_ticket_events_ticket
    ON ticket_events(ticket_id, created_at, id);

-- ─── 7. audit_logs: журнал действий администраторов ───
CREATE TABLE IF NOT EXISTS audit_logs (
    id          SERIAL PRIMARY KEY,
    actor_id    INTEGER REFERENCES users(id) ON DELETE SET NULL,
    actor_name  VARCHAR(128) NOT NULL,
    actor_role  VARCHAR(20) NOT NULL,
    action      VARCHAR(64) NOT NULL,
    entity_type VARCHAR(32) NOT NULL,
    entity_id   INTEGER,
    summary     TEXT NOT NULL,
    details     JSONB,
    created_at  TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS idx_audit_logs_created ON audit_logs(created_at DESC, id DESC);
CREATE INDEX IF NOT EXISTS idx_audit_logs_action  ON audit_logs(action);
CREATE INDEX IF NOT EXISTS idx_audit_logs_actor   ON audit_logs(actor_id);

-- ─── 8. system_settings: синглтон настроек ───
CREATE TABLE IF NOT EXISTS system_settings (
    id                   INTEGER PRIMARY KEY DEFAULT 1 CHECK (id = 1),
    yellow_threshold     INTEGER NOT NULL DEFAULT 2,
    red_threshold        INTEGER NOT NULL DEFAULT 4,
    critical_forces_red  BOOLEAN NOT NULL DEFAULT TRUE,
    ai_analysis_enabled  BOOLEAN NOT NULL DEFAULT TRUE,
    map_refresh_seconds  INTEGER NOT NULL DEFAULT 30,
    updated_at           TIMESTAMPTZ NOT NULL DEFAULT now()
);
INSERT INTO system_settings (id) VALUES (1) ON CONFLICT (id) DO NOTHING;

-- ─── 9. prevented_tickets: отменённые заявки (дубли) ───
CREATE TABLE IF NOT EXISTS prevented_tickets (
    id              SERIAL PRIMARY KEY,
    author_id       INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    room_id         INTEGER NOT NULL REFERENCES rooms(id) ON DELETE CASCADE,
    workstation_ids INTEGER[] NOT NULL DEFAULT '{}',
    ai_summary      TEXT,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);
CREATE INDEX IF NOT EXISTS idx_prevented_tickets_room
    ON prevented_tickets(room_id, created_at);

COMMIT;
