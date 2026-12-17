-- Рабочие места (ПК) в аудиториях
CREATE TABLE workstations (
    id SERIAL PRIMARY KEY,
    room_id INTEGER NOT NULL REFERENCES rooms(id) ON DELETE CASCADE,
    label VARCHAR(50) NOT NULL,  -- например, "PC-01"
    pos_x DOUBLE PRECISION NOT NULL,  -- координата X на схеме
    pos_y DOUBLE PRECISION NOT NULL,  -- координата Y на схеме
    status workstation_status NOT NULL DEFAULT 'ok',
    specs JSONB NOT NULL DEFAULT '{}',  -- характеристики для ИИ (ОС, CPU, RAM и т.д.)
    qr_token VARCHAR(64) UNIQUE,  -- токен для QR-кода на мониторе
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),

    -- Уникальность: в одной аудитории не может быть двух ПК с одинаковым label
    CONSTRAINT uq_room_label UNIQUE (room_id, label)
);

CREATE TRIGGER workstations_updated_at
    BEFORE UPDATE ON workstations
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- Индексы
CREATE INDEX idx_workstations_room_id ON workstations(room_id);
CREATE INDEX idx_workstations_status ON workstations(status);
CREATE INDEX idx_workstations_qr_token ON workstations(qr_token);

-- GIN-индекс для быстрого поиска по JSONB specs
CREATE INDEX idx_workstations_specs ON workstations USING GIN (specs);

-- Пример формата specs:
-- {
--   "os": "Windows 11 Pro",
--   "cpu": "Intel Core i5-10400",
--   "ram": "16GB DDR4",
--   "disks": ["C: 256GB SSD", "D: 500GB HDD"],
--   "monitor": "Dell P2422H",
--   "software": ["VS Code", "Chrome", "Visual Studio 2022"]
-- }