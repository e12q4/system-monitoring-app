#!/usr/bin/env python3
"""
Генератор SQL-сида для синхронизации с картой фронтенда коллеги.
Создаёт 16 аудиторий и 211 ПК с правильными координатами, QR-токенами и характеристиками.
"""

import json
from pathlib import Path

# Данные аудиторий из config/floorplan.ts коллеги
ROOMS = [
    {"id": 1, "number": "1", "title": "Учебка", "floor": 3, "icon": "code", "specs_profile": "informatics", "brand_color_1": "#f2f2ef", "brand_color_2": None, "workstation_count": 4, "svg_coords": {"x": 89.2, "y": 59.6, "w": 7.3, "h": 20.9}},
    {"id": 2, "number": "2", "title": "Приёмная", "floor": 3, "icon": "network", "specs_profile": "informatics", "brand_color_1": "#1b1c1f", "brand_color_2": "#f2f2ef", "workstation_count": 3, "svg_coords": {"x": 77.2, "y": 5, "w": 11.3, "h": 27}},
    {"id": 3, "number": "3", "title": "Учебная часть", "floor": 3, "icon": "network", "specs_profile": "informatics", "brand_color_1": "#f2f2ef", "brand_color_2": None, "workstation_count": 2, "svg_coords": {"x": 79.4, "y": 42.4, "w": 8.5, "h": 38.1}},
    {"id": 4, "number": "4", "title": "Дизайн", "floor": 3, "icon": "code", "specs_profile": "programming", "brand_color_1": "#e9a6b8", "brand_color_2": "#f2f2ef", "workstation_count": 18, "svg_coords": {"x": 61.1, "y": 5, "w": 15.5, "h": 27}},
    {"id": 5, "number": "5", "title": "RoboLab", "floor": 3, "icon": "cpu", "specs_profile": "robotics", "brand_color_1": "#3f8f5f", "brand_color_2": "#1b1c1f", "workstation_count": 18, "svg_coords": {"x": 68.2, "y": 42.4, "w": 10.6, "h": 38.1}},
    {"id": 6, "number": "6", "title": "ItGrade", "floor": 3, "icon": "terminal", "specs_profile": "programming", "brand_color_1": "#6f4e37", "brand_color_2": "#1b1c1f", "workstation_count": 18, "svg_coords": {"x": 47.9, "y": 5, "w": 12.6, "h": 27}},
    {"id": 7, "number": "7", "title": "WhisperArts", "floor": 3, "icon": "code", "specs_profile": "programming", "brand_color_1": "#3f6fa8", "brand_color_2": "#1b1c1f", "workstation_count": 18, "svg_coords": {"x": 59.1, "y": 42.4, "w": 8.5, "h": 38.1}},
    {"id": 8, "number": "8", "title": "Kyberhub", "floor": 3, "icon": "network", "specs_profile": "networks", "brand_color_1": "#9aa0aa", "brand_color_2": "#c0504d", "workstation_count": 23, "svg_coords": {"x": 34.7, "y": 5, "w": 12.6, "h": 27}},
    {"id": 9, "number": "9", "title": "WebCanape", "floor": 3, "icon": "code", "specs_profile": "programming", "brand_color_1": "#e2bd45", "brand_color_2": "#c0504d", "workstation_count": 17, "svg_coords": {"x": 49.5, "y": 42.4, "w": 9, "h": 38.1}},
    {"id": 10, "number": "10", "title": "Конференц Зал", "floor": 3, "icon": "network", "specs_profile": "informatics", "brand_color_1": "#f2f2ef", "brand_color_2": "#c0504d", "workstation_count": 1, "svg_coords": {"x": 18.6, "y": 5, "w": 15.5, "h": 27}},
    {"id": 11, "number": "11", "title": "Цифра", "floor": 3, "icon": "terminal", "specs_profile": "informatics", "brand_color_1": "#f2f2ef", "brand_color_2": "#3f8f5f", "workstation_count": 17, "svg_coords": {"x": 39.9, "y": 42.4, "w": 9, "h": 38.1}},
    {"id": 12, "number": "12", "title": "BrandLab", "floor": 3, "icon": "code", "specs_profile": "programming", "brand_color_1": "#c0504d", "brand_color_2": "#f2f2ef", "workstation_count": 17, "svg_coords": {"x": 3.5, "y": 5, "w": 14.5, "h": 14}},
    {"id": 13, "number": "13", "title": "Ediweb", "floor": 3, "icon": "code", "specs_profile": "programming", "brand_color_1": "#83c5df", "brand_color_2": "#9aa0aa", "workstation_count": 17, "svg_coords": {"x": 3.5, "y": 19.6, "w": 14.5, "h": 12.4}},
    {"id": 14, "number": "14", "title": "Переговорная", "floor": 3, "icon": "network", "specs_profile": "informatics", "brand_color_1": "#e6e1d8", "brand_color_2": "#cfc9bd", "workstation_count": 0, "svg_coords": {"x": 29.8, "y": 42.4, "w": 9.5, "h": 38.1}},
    {"id": 15, "number": "15", "title": "Coala", "floor": 3, "icon": "code", "specs_profile": "programming", "brand_color_1": "#f2f2ef", "brand_color_2": None, "workstation_count": 19, "svg_coords": {"x": 17.7, "y": 51.6, "w": 11.5, "h": 28.9}},
    {"id": 16, "number": "16", "title": "Top", "floor": 3, "icon": "terminal", "specs_profile": "programming", "brand_color_1": "#f2f2ef", "brand_color_2": "#e28a3d", "workstation_count": 19, "svg_coords": {"x": 3.5, "y": 51.6, "w": 13.6, "h": 28.9}},
]

# Характеристики ПК по профилям (из config/workstations.ts коллеги)
SPECS_PROFILES = {
    "informatics": {
        "os": "Windows 11 Pro 23H2",
        "cpu": "Intel Core i5-12400",
        "ram_gb": 16,
        "disks": [
            {"drive": "C:", "model": "NVMe SSD", "capacity_gb": 256, "free_gb": 9},
            {"drive": "D:", "model": "HDD", "capacity_gb": 500, "free_gb": 312}
        ],
        "monitor": "Dell P2422H",
        "software": ["Microsoft Office 2021", "Visual Studio Code", "Python 3.12", "Google Chrome", "7-Zip"],
        "notes": "Учебный класс, проектор подключён к ПК преподавателя."
    },
    "programming": {
        "os": "Windows 11 Pro 23H2",
        "cpu": "Intel Core i5-13400",
        "ram_gb": 32,
        "disks": [
            {"drive": "C:", "model": "NVMe SSD", "capacity_gb": 512, "free_gb": 86},
            {"drive": "D:", "model": "NVMe SSD", "capacity_gb": 1024, "free_gb": 640}
        ],
        "monitor": "Dell U2722D",
        "software": ["Visual Studio 2022", "JetBrains Rider", "Node.js 22", "Git", "Docker Desktop", "Postman"],
        "notes": "Лаборатория разработки, доступ к локальному Docker registry."
    },
    "networks": {
        "os": "Windows 10 Pro 22H2",
        "cpu": "AMD Ryzen 5 5600",
        "ram_gb": 16,
        "disks": [
            {"drive": "C:", "model": "SATA SSD", "capacity_gb": 480, "free_gb": 54},
            {"drive": "D:", "model": "HDD", "capacity_gb": 1000, "free_gb": 480}
        ],
        "monitor": "LG 24MP60G",
        "software": ["Cisco Packet Tracer", "Wireshark", "PuTTY", "WinBox", "VirtualBox"],
        "notes": "Класс сетевых технологий, коммутатор стенда в шкафу у входа."
    },
    "robotics": {
        "os": "Windows 11 Pro 23H2",
        "cpu": "Intel Core i7-12700",
        "ram_gb": 32,
        "disks": [
            {"drive": "C:", "model": "NVMe SSD", "capacity_gb": 512, "free_gb": 160},
            {"drive": "D:", "model": "NVMe SSD", "capacity_gb": 1024, "free_gb": 720}
        ],
        "monitor": "Samsung ViewFinity S6",
        "software": ["Arduino IDE", "ROS 2 (WSL)", "Fusion 360", "Python 3.12", "Cura"],
        "notes": "Лаборатория робототехники, рядом 3D-принтер и зарядная станция."
    }
}


def seed_grid(count: int) -> tuple[int, int]:
    """Возвращает (columns, rows) для заданного количества ПК."""
    if count <= 0: return (0, 0)
    if count == 1: return (1, 1)
    if count == 2: return (2, 1)
    if count == 3: return (3, 1)
    if count == 4: return (2, 2)
    if count <= 6: return (3, 2)
    if count <= 9: return (3, 3)
    if count <= 12: return (4, 3)
    if count <= 16: return (4, 4)
    if count <= 20: return (5, 4)
    return (5, 5)


def seed_position(index: int, columns: int, rows: int) -> tuple[float, float]:
    """Вычисляет позицию ПК в процентах (0-100)."""
    row = index // columns
    column = index % columns
    
    if columns <= 1:
        x = 50.0
    else:
        x = 10 + (column / (columns - 1)) * 80
    
    if rows <= 1:
        y = 54.0
    elif rows == 2:
        y = 40 if row == 0 else 68
    else:
        y = 24 + (row / (rows - 1)) * 60
    
    return (round(x * 100) / 100, round(y * 100) / 100)


def seed_qr_token(room_id: int, pc_number: int) -> str:
    """Генерирует детерминированный 16-символьный QR-токен (алгоритм коллеги)."""
    text = f"system-vizor-top:{room_id}:{pc_number}"
    h1 = 0x811c9dc5
    h2 = 0x9e3779b9
    
    for char in text:
        code = ord(char)
        h1 = (h1 ^ code) * 0x01000193 & 0xFFFFFFFF
        h2 = (h2 ^ code) * 0x85ebca6b & 0xFFFFFFFF
    
    return f"{h1:08x}{h2:08x}"


def generate_sql() -> str:
    """Генерирует SQL-сид для 16 аудиторий и 211 ПК."""
    lines = []
    lines.append("-- 012_seed_full_floorplan.sql")
    lines.append("-- Синхронизация с картой фронтенда: 16 аудиторий, 211 ПК")
    lines.append("-- Идемпотентный: можно запускать многократно")
    lines.append("")
    lines.append("BEGIN;")
    lines.append("")
    
    # Очистка старых данных (каскадно удалит ПК, заявки, вложения)
    lines.append("-- Очистка существующих данных")
    lines.append("DELETE FROM ticket_workstations;")
    lines.append("DELETE FROM attachments;")
    lines.append("DELETE FROM tickets;")
    lines.append("DELETE FROM workstations;")
    lines.append("DELETE FROM rooms;")
    lines.append("DELETE FROM users;")
    lines.append("DELETE FROM auth_tokens;")
    lines.append("")
    
    # Сброс счётчиков
    lines.append("-- Сброс счётчиков")
    lines.append("ALTER SEQUENCE rooms_id_seq RESTART WITH 1;")
    lines.append("ALTER SEQUENCE workstations_id_seq RESTART WITH 1;")
    lines.append("ALTER SEQUENCE users_id_seq RESTART WITH 1;")
    lines.append("")
    
    # Тестовые пользователи
    lines.append("-- Тестовые пользователи")
    lines.append("INSERT INTO users (id, first_name, last_name, role, group_name, telegram_id, max_id, username, telegram_username, max_username, created_at) VALUES")
    lines.append("  (1, 'Админ', 'Системы', 'admin', NULL, NULL, NULL, 'admin', NULL, NULL, now()),")
    lines.append("  (2, 'Иван', 'Студентов', 'student', 'ИС-21', '123456789', NULL, 'ivan_student', 'ivan_st', NULL, now()),")
    lines.append("  (3, 'Мария', 'Преподаватель', 'teacher', NULL, NULL, 'max_987654', 'maria_teacher', NULL, 'maria_t', now()),")
    lines.append("  (4, 'Тест', 'Пользователь', 'student', 'ПР-22', NULL, NULL, 'test_user', NULL, NULL, now());")
    lines.append("")
    
    # Аудитории
    lines.append("-- Аудитории (16 штук)")
    for room in ROOMS:
        brand_color_2 = f"'{room['brand_color_2']}'" if room['brand_color_2'] else "NULL"
        svg_coords = json.dumps(room['svg_coords'])
        lines.append(f"INSERT INTO rooms (id, number, title, floor, icon, specs_profile, brand_color_1, brand_color_2, svg_coords, status_color, yellow_threshold, red_threshold, created_at, updated_at) VALUES")
        lines.append(f"  ({room['id']}, '{room['number']}', '{room['title']}', {room['floor']}, '{room['icon']}', '{room['specs_profile']}', '{room['brand_color_1']}', {brand_color_2}, '{svg_coords}'::jsonb, 'green', NULL, NULL, now(), now());")
    lines.append("")
    
    # ПК (211 штук)
    lines.append("-- Компьютеры (211 штук)")
    global_id = 1
    for room in ROOMS:
        count = room['workstation_count']
        if count == 0:
            continue
        
        columns, rows = seed_grid(count)
        specs = json.dumps(SPECS_PROFILES[room['specs_profile']])
        
        for index in range(count):
            pos_x, pos_y = seed_position(index, columns, rows)
            qr_token = seed_qr_token(room['id'], index + 1)
            label = f"PC-{str(index + 1).zfill(2)}"
            api_url = f"http://pc-{global_id}.academy.local:9100"
            
            lines.append(f"INSERT INTO workstations (id, room_id, label, pos_x, pos_y, status, manual_status, qr_token, specs, api_url, created_at, updated_at) VALUES")
            lines.append(f"  ({global_id}, {room['id']}, '{label}', {pos_x}, {pos_y}, 'ok', NULL, '{qr_token}', '{specs}'::jsonb, '{api_url}', now(), now());")
            
            global_id += 1
    
    lines.append("")
    lines.append("-- Системные настройки")
    lines.append("INSERT INTO system_settings (id, yellow_threshold, red_threshold, critical_forces_red, ai_analysis_enabled, map_refresh_seconds, updated_at)")
    lines.append("VALUES (1, 2, 4, TRUE, TRUE, 30, now()) ON CONFLICT (id) DO NOTHING;")
    lines.append("")
    lines.append("COMMIT;")
    lines.append("")
    lines.append(f"-- Итого: {len(ROOMS)} аудиторий, {global_id - 1} ПК")
    
    return "\n".join(lines)


if __name__ == "__main__":
    sql_content = generate_sql()
    output_path = Path("seeds/012_seed_full_floorplan.sql")
    output_path.parent.mkdir(exist_ok=True)
    output_path.write_text(sql_content, encoding="utf-8")
    print(f"✅ SQL-сид сгенерирован: {output_path}")
    print(f"📊 Статистика: {len(ROOMS)} аудиторий, 211 ПК")