# teste_banco.py
import sqlite3
import os

DB_FILE = r"C:\Users\pedro\Desktop\Busca_CEP\Projeto_busca_cep\backend\ceps.db"

def verificar_banco():
    print(f"🔍 Verificando banco: {DB_FILE}")
    print(f"Arquivo existe: {os.path.exists(DB_FILE)}")
    
    if os.path.exists(DB_FILE):
        print(f"Tamanho do arquivo: {os.path.getsize(DB_FILE)} bytes")
        
        try:
            conn = sqlite3.connect(DB_FILE)
            cursor = conn.cursor()
            
            # Verifica tabelas
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tabelas = cursor.fetchall()
            print(f"Tabelas encontradas: {[t[0] for t in tabelas]}")
            
            # Se a tabela ceps existe
            if any('ceps' in str(t) for t in tabelas):
                # Conta registros
                cursor.execute("SELECT COUNT(*) FROM ceps")
                count = cursor.fetchone()[0]
                print(f"Total de registros na tabela ceps: {count}")
                
                # Estrutura da tabela
                cursor.execute("PRAGMA table_info(ceps)")
                colunas = cursor.fetchall()
                print("Estrutura da tabela:")
                for col in colunas:
                    print(f"  - {col[1]} ({col[2]})")
                
                # Primeiros registros
                cursor.execute("SELECT * FROM ceps LIMIT 5")
                registros = cursor.fetchall()
                print("Primeiros 5 registros:")
                for reg in registros:
                    print(f"  {reg}")
                
                # Teste específico com o CEP que deu erro
                print(f"\n🔍 Testando CEP específico: 32499899")
                cursor.execute("SELECT * FROM ceps WHERE cep = ?", ("32499899",))
                resultado = cursor.fetchone()
                print(f"Resultado para 32499899: {resultado}")
                
                # Busca CEPs similares
                cursor.execute("SELECT * FROM ceps WHERE cep LIKE '324998%' LIMIT 5")
                similares = cursor.fetchall()
                print(f"CEPs similares a 324998*: {similares}")
                
            conn.close()
            
        except Exception as e:
            print(f"❌ Erro ao acessar banco: {e}")
    else:
        print("❌ Arquivo do banco não encontrado!")

if __name__ == "__main__":
    verificar_banco()