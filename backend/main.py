# main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import sqlite3
import os

app = FastAPI(title="API de CEP", version="1.0.0")

# CORS para permitir acesso de qualquer origem
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Caminho do banco (relativo para funcionar em qualquer ambiente)
DB_FILE = "ceps.db"

def get_db_connection():
    if not os.path.exists(DB_FILE):
        raise HTTPException(status_code=500, detail="Banco de dados não encontrado")
    
    try:
        conn = sqlite3.connect(DB_FILE)
        conn.row_factory = sqlite3.Row
        return conn
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro de conexão: {str(e)}")

def normalize_cep(cep: str) -> str:
    return cep.replace("-", "").replace(" ", "").replace("\r", "").replace("\n", "").strip()

@app.get("/")
def root():
    return FileResponse("frontend/index.html")

@app.get("/health")
def health_check():
    try:
        conn = get_db_connection()
        cursor = conn.execute("SELECT COUNT(*) FROM ceps")
        count = cursor.fetchone()[0]
        conn.close()
        return {"status": "healthy", "total_ceps": count}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

@app.get("/segmento/{cep}")
def get_segmento(cep: str):
    cep_normalizado = normalize_cep(cep)
    
    if len(cep_normalizado) != 8 or not cep_normalizado.isdigit():
        raise HTTPException(status_code=400, detail="CEP deve ter 8 dígitos")
    
    try:
        conn = get_db_connection()
        cursor = conn.execute("SELECT segmento FROM ceps WHERE cep = ?", (cep_normalizado,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {"cep": cep_normalizado, "segmento": row["segmento"]}
        else:
            raise HTTPException(status_code=404, detail=f"CEP {cep_normalizado} não encontrado")
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro interno: {str(e)}")

# Serve arquivos estáticos
app.mount("/static", StaticFiles(directory="frontend"), name="static")

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)