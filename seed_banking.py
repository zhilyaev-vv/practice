import random
import psycopg2
from datetime import datetime, timedelta

conn = psycopg2.connect(host="localhost", dbname="banking",
                        user="student", password="student123")
cur = conn.cursor()

# 200 клиентов
first_names = ["Иван","Мария","Алексей","Ольга","Дмитрий","Анна","Сергей","Елена"]
last_names = ["Петров","Сидорова","Кузнецов","Смирнова","Попов","Волкова"]
for i in range(200):
    fn = random.choice(first_names) + " " + random.choice(last_names)
    em = f"user{i}@example.com"
    cur.execute("INSERT INTO clients (full_name, email) VALUES (%s,%s) ON CONFLICT DO NOTHING", (fn, em))

conn.commit()
cur.execute("SELECT id FROM clients")
client_ids = [r[0] for r in cur.fetchall()]

# по 1-3 счёта на клиента
currencies = ["RUB","USD","EUR"]
account_ids = []
for cid in client_ids:
    for _ in range(random.randint(1,3)):
        acc_num = "40" + "".join(str(random.randint(0,9)) for _ in range(18))
        cur.execute(
            "INSERT INTO accounts (client_id, account_number, currency, balance) "
            "VALUES (%s,%s,%s,%s) ON CONFLICT DO NOTHING RETURNING id",
            (cid, acc_num, random.choice(currencies), round(random.uniform(0,500000),2))
        )
        row = cur.fetchone()
        if row:
            account_ids.append(row[0])

conn.commit()

# 5000 транзакций за последний год
start = datetime.now() - timedelta(days=365)
for _ in range(5000):
    acc = random.choice(account_ids)
    amt = round(random.uniform(-50000, 50000), 2)
    tx_type = "credit" if amt >= 0 else "debit"
    ts = start + timedelta(seconds=random.randint(0, 365*24*3600))
    cur.execute(
        "INSERT INTO transactions (account_id, amount, tx_type, description, created_at) "
        "VALUES (%s,%s,%s,%s,%s)",
        (acc, abs(amt), tx_type, "random transfer", ts)
    )

conn.commit()
print("clients:", len(client_ids))
print("accounts:", len(account_ids))
cur.execute("SELECT count(*) FROM transactions")
print("transactions:", cur.fetchone()[0])
cur.close()
conn.close()
