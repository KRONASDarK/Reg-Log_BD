# Регистрация и авторизация в БД.

PSQL запрос на зоздание БД:
CREATE TABLE Users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    password_hash TEXT NOT NULL
);
