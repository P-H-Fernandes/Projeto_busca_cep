import sqlite3
import csv

# Nome do CSV com os dados
CSV_FILE = "ceps.csv"
# Nome do banco
DB_FILE = "ceps.db"

# Conectar ao banco
conn = sqlite3.connect(DB_FILE)
cursor = conn.cursor()

with open(CSV_FILE, newline="", encoding="utf-8") as csvfile:
    reader = csv.DictReader(csvfile, delimiter=";")
    for row in reader:
        cep = row["CEP"].strip()
        segmento = int(row["Segmento"])
        try:
            cursor.execute("INSERT INTO ceps (cep, segmento) VALUES (?, ?)", (cep, segmento))
        except sqlite3.IntegrityError:
            print(f"⚠️ CEP {cep} já existe, ignorando.")

conn.commit()
conn.close()

print("✅ Importação concluída com sucesso!")
