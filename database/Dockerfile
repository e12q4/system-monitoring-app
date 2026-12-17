FROM postgres:16-alpine

# Копируем все SQL-файлы из папок migrations и seeds прямо в папку инициализации Postgres.
# Postgres автоматически выполнит их в алфавитном порядке (001..., 002..., 010...)
# после того, как сервер полностью запустится и будет готов принимать подключения.
COPY migrations/*.sql /docker-entrypoint-initdb.d/
COPY seeds/*.sql /docker-entrypoint-initdb.d/

# Кастомный ENTRYPOINT больше не нужен, используем стандартный от Postgres