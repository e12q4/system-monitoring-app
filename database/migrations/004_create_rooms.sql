-- Аудитории академии
CREATE TABLE rooms (
    id SERIAL PRIMARY KEY,
    number VARCHAR(20) NOT NULL UNIQUE,  -- номер аудитории (например, "301")
    floor INTEGER NOT NULL,
    svg_coords JSONB NOT NULL,  -- координаты полигона для SVG-карты
    status_color room_status_color NOT NULL DEFAULT 'green',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

CREATE TRIGGER rooms_updated_at
    BEFORE UPDATE ON rooms
    FOR EACH ROW
    EXECUTE FUNCTION update_updated_at_column();

-- Пример формата svg_coords:
-- {"points": [[0,0], [100,0], [100,50], [0,50]]}