-- Тестовые данные для разработки и демонстрации

-- 1. Пользователи
INSERT INTO users (first_name, last_name, role, group_name, telegram_id, max_id) VALUES
('Иван', 'Петров', 'student', 'ИС-21', '123456789', NULL),
('Алексей', 'Смирнов', 'student', 'ИС-22', '234567890', NULL),
('Мария', 'Иванова', 'teacher', NULL, '345678901', NULL),
('Дмитрий', 'Козлов', 'admin', NULL, '456789012', 'max_admin_001');

-- 2. Аудитории (3 штуки)
INSERT INTO rooms (number, floor, svg_coords, status_color) VALUES
('301', 3, '{"points": [[0,0], [200,0], [200,150], [0,150]]}', 'green'),
('302', 3, '{"points": [[220,0], [420,0], [420,150], [220,150]]}', 'yellow'),
('405', 4, '{"points": [[0,170], [200,170], [200,320], [0,320]]}', 'green');

-- 3. Рабочие места (12 ПК в аудитории 301)
INSERT INTO workstations (room_id, label, pos_x, pos_y, status, specs, qr_token) VALUES
(1, 'PC-01', 30, 30, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc01'),
(1, 'PC-02', 90, 30, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc02'),
(1, 'PC-03', 150, 30, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc03'),
(1, 'PC-04', 30, 80, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc04'),
(1, 'PC-05', 90, 80, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc05'),
(1, 'PC-06', 150, 80, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc06'),
(1, 'PC-07', 30, 130, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc07'),
(1, 'PC-08', 90, 130, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc08'),
(1, 'PC-09', 150, 130, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc09'),
(1, 'PC-10', 30, 180, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc10'),
(1, 'PC-11', 90, 180, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc11'),
(1, 'PC-12', 150, 180, 'ok', '{"os": "Windows 11 Pro", "cpu": "Intel Core i5-10400", "ram": "16GB DDR4", "disks": ["C: 256GB SSD", "D: 500GB HDD"], "monitor": "Dell P2422H", "software": ["VS Code", "Chrome", "Visual Studio 2022"]}', 'qr_room301_pc12');

-- 4. Тестовая заявка
INSERT INTO tickets (author_id, room_id, description, status, priority, ai_summary, ai_advice_shown) VALUES
(1, 1, 'На ПК-04 не включается монитор', 'new', 'normal', 'Неисправность монитора PC-04: отсутствует изображение. Проверить кабель питания и DisplayPort.', FALSE);

-- 5. Связь заявки с ПК
INSERT INTO ticket_workstations (ticket_id, workstation_id) VALUES
(1, 4);  -- ticket 1 связан с workstation 4 (PC-04)

-- 6. Тестовое вложение
INSERT INTO attachments (ticket_id, file_url, file_type, file_size) VALUES
(1, '/uploads/tickets/1/photo1.jpg', 'image', 245678);