-- ENUM типы для всей системы
-- Создаются первыми, т.к. используются в других таблицах

-- Роли пользователей
CREATE TYPE user_role AS ENUM ('student', 'teacher', 'admin');

-- Статусы заявок
CREATE TYPE ticket_status AS ENUM ('new', 'in_progress', 'resolved');

-- Статусы рабочих мест (ПК)
CREATE TYPE workstation_status AS ENUM ('ok', 'warning', 'broken');

-- Цветовые статусы аудиторий (кэшируемое значение)
CREATE TYPE room_status_color AS ENUM ('green', 'yellow', 'red');

-- Провайдеры мессенджеров
CREATE TYPE auth_provider AS ENUM ('telegram', 'max');

-- Статусы токенов авторизации
CREATE TYPE auth_token_status AS ENUM ('pending', 'confirmed', 'expired');

-- Типы вложений
CREATE TYPE attachment_type AS ENUM ('image', 'video');

-- Приоритеты заявок (для ИИ-анализа)
CREATE TYPE ticket_priority AS ENUM ('normal', 'critical');