from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import sqlite3

app = FastAPI()

# Configura o CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite que qualquer origem acesse a API
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_FILE = "ceps.db"

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def normalize_cep(cep: str) -> str:
    """Remove traços, espaços e quebras de linha"""
    return cep.replace("-", "").replace(" ", "").replace("\r", "").replace("\n", "")

@app.get("/")
def home():
    return {"status": "API rodando com sucesso 🚀"}

@app.get("/segmento/{cep}")
def get_segmento(cep: str):
    cep = normalize_cep(cep)
    
    if len(cep) != 8 or not cep.isdigit():
        raise HTTPException(status_code=400, detail="CEP inválido")

    conn = get_db_connection()
    cursor = conn.execute("SELECT segmento FROM ceps WHERE cep = ?", (cep,))
    row = cursor.fetchone()
    conn.close()

    if row:
        return {"cep": cep, "segmento": row["segmento"]}
    else:
        raise HTTPException(status_code=404, detail="CEP não encontrado")

