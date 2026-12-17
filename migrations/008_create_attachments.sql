-- Вложения к заявкам (фото/видео)
-- ВАЖНО: сами файлы хранятся на диске, в БД только путь
CREATE TABLE attachments (
    id SERIAL PRIMARY KEY,
    ticket_id INTEGER NOT NULL REFERENCES tickets(id) ON DELETE CASCADE,
    file_url VARCHAR(500) NOT NULL,  -- относительный путь: /uploads/tickets/105/photo1.jpg
    file_type attachment_type NOT NULL,
    file_size INTEGER,  -- размер в байтах (опционально)
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE INDEX idx_attachments_ticket_id ON attachments(ticket_id);