# Шпаргалка: Linux + Git + PostgreSQL

## Linux: навигация и файлы
pwd                          # где я
ls -la                       # список файлов с правами и скрытыми
cd /путь                     # перейти
cd ~                         # в домашнюю папку
cd ..                        # на уровень выше
mkdir -p путь/папка          # создать папку (с родителями)
touch file                   # создать пустой файл
cp -r src dst                # копировать (с папками)
mv src dst                   # переместить/переименовать
rm -rf путь                  # удалить рекурсивно (осторожно!)

## Linux: права
chmod +x file                # сделать исполняемым
chmod 644 file               # rw-r--r--
ls -l                        # посмотреть права

## Linux: поиск
grep -r "текст" путь         # искать текст рекурсивно
find . -name "*.py"          # найти файлы по имени

## Linux: процессы и память
ps aux                       # все процессы
top                          # живые процессы (q — выход)
free -h                      # память и swap
df -h                        # место на дисках
kill PID                     # убить процесс

## Linux: пакеты (Debian)
apt update && apt install -y пакет
apt remove пакет

## Python / venv
python3 --version
python3 -m venv venv         # создать окружение
source venv/bin/activate     # активировать (в приглашении появится (venv))
deactivate                   # выйти
pip install пакет
pip freeze > requirements.txt

## Git: базовая работа
git --version
git config --global user.name "Имя"
git config --global user.email "mail@example.com"
git init                     # создать репозиторий
git status                   # что изменено
git diff                     # что именно изменено
git add file                 # в индекс
git add .                    # всё
git commit -m "сообщение"    # коммит
git log --oneline            # история
git branch                   # список веток
git checkout -b ветка        # создать и переключиться
git remote add origin URL    # привязать удалённый
git push -u origin main      # отправить + tracking
git pull                     # забрать изменения

## PostgreSQL: подключение
sudo -u postgres psql        # как суперпользователь
psql -h localhost -U student -d banking   # как student

## PostgreSQL: внутри psql
\q                           # выйти
\l                           # список БД
\c имя_бд                    # переключиться на БД
\dt                          # список таблиц
\d таблица                   # структура таблицы
\du                          # список ролей

## PostgreSQL: SQL (DDL)
CREATE DATABASE banking;
CREATE USER student WITH PASSWORD 'student123';
GRANT ALL PRIVILEGES ON DATABASE banking TO student;
GRANT ALL ON SCHEMA public TO student;     -- для PG15+
ALTER DATABASE banking OWNER TO student;

CREATE TABLE clients (
  id SERIAL PRIMARY KEY,
  full_name TEXT NOT NULL,
  email TEXT UNIQUE,
  created_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE accounts (
  id SERIAL PRIMARY KEY,
  client_id INT NOT NULL REFERENCES clients(id),
  account_number TEXT UNIQUE NOT NULL,
  currency CHAR(3) NOT NULL DEFAULT 'RUB',
  balance NUMERIC(15,2) NOT NULL DEFAULT 0,
  opened_at TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE transactions (
  id SERIAL PRIMARY KEY,
  account_id INT NOT NULL REFERENCES accounts(id),
  amount NUMERIC(15,2) NOT NULL,
  tx_type TEXT NOT NULL CHECK (tx_type IN ('debit','credit')),
  description TEXT,
  created_at TIMESTAMPTZ DEFAULT now()
);

## PostgreSQL: SQL (DML)
INSERT INTO clients (full_name, email) VALUES ('Иван', 'i@ex.com');
SELECT * FROM clients;
SELECT c.full_name, count(t.id), sum(t.amount)
FROM clients c
JOIN accounts a ON a.client_id = c.id
JOIN transactions t ON t.account_id = a.id
GROUP BY c.full_name
ORDER BY sum(t.amount) DESC
LIMIT 5;

## Артефакты учебного проекта
- БД: banking, пользователь student / student123
- Таблицы: clients, accounts, transactions (FK-связи)
- Данные: ~204 клиента, ~415 счетов, 5000 транзакций
- Скрипт генерации: ~/practice/seed_banking.py
- Окружение: ~/practice/venv (psycopg2-binary)
