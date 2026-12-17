-- Токены для авторизации через ботов (живут 5 минут)
CREATE TABLE auth_tokens (
    id SERIAL PRIMARY KEY,
    token VARCHAR(64) NOT NULL UNIQUE,  -- UUID или 6-значный код
    user_id INTEGER REFERENCES users(id) ON DELETE SET NULL,
    provider auth_provider NOT NULL,
    status auth_token_status NOT NULL DEFAULT 'pending',
    messenger_user_id VARCHAR(50),  -- ID пользователя в мессенджере
    expires_at TIMESTAMP WITH TIME ZONE NOT NULL,
    confirmed_at TIMESTAMP WITH TIME ZONE,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Индексы для быстрого поиска
CREATE INDEX idx_auth_tokens_token ON auth_tokens(token);
CREATE INDEX idx_auth_tokens_expires_at ON auth_tokens(expires_at);
CREATE INDEX idx_auth_tokens_status ON auth_tokens(status);