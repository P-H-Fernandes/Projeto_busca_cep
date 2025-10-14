import csv
import sqlite3
import os
from datetime import datetime

def converter_csv_para_db():
    """
    Converte ceps.csv para ceps.db (CSV com separador ;)
    """
    arquivo_csv = "ceps.csv"
    arquivo_db = "ceps.db"
    
    print("🔄 CONVERTENDO ceps.csv → ceps.db")
    print("=" * 40)
    
    # Verificar se CSV existe
    if not os.path.exists(arquivo_csv):
        print(f"❌ Arquivo {arquivo_csv} não encontrado na pasta atual!")
        return False
    
    # Fazer backup do banco existente
    if os.path.exists(arquivo_db):
        backup_name = f"backup_ceps_{datetime.now().strftime('%Y%m%d_%H%M%S')}.db"
        os.rename(arquivo_db, backup_name)
        print(f"�� Banco existente salvo como: {backup_name}")
    
    try:
        # Conectar e criar banco
        print(f"🔧 Criando banco de dados...")
        conn = sqlite3.connect(arquivo_db)
        cursor = conn.cursor()
        
        # Criar tabela
        cursor.execute('''
            CREATE TABLE ceps (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                cep TEXT NOT NULL UNIQUE,
                segmento TEXT NOT NULL
            )
        ''')
        
        # Criar índice para performance
        cursor.execute('CREATE INDEX idx_cep ON ceps(cep)')
        print("✅ Tabela criada!")
        
        # Ler e processar CSV com separador ;
        print(f"📖 Lendo arquivo {arquivo_csv} (separador: ';')...")
        
        with open(arquivo_csv, 'r', encoding='utf-8') as file:
            # IMPORTANTE: delimiter=';' para ponto e vírgula
            csv_reader = csv.reader(file, delimiter=';')
            
            linhas_processadas = 0
            linhas_ignoradas = 0
            primeira_linha = True
            
            for linha_num, linha in enumerate(csv_reader, 1):
                # Debug: mostrar primeiras linhas
                if linha_num <= 3:
                    print(f"🔍 Linha {linha_num}: {linha}")
                
                if len(linha) >= 2:
                    cep_original = linha[0].strip()
                    segmento = linha[1].strip()
                    
                    # Pular cabeçalho
                    if primeira_linha and cep_original.upper() == 'CEP':
                        print("📋 Cabeçalho detectado, pulando...")
                        primeira_linha = False
                        continue
                    
                    primeira_linha = False
                    
                    # Limpar CEP (remover hífen, espaços)
                    cep_limpo = cep_original.replace('-', '').replace(' ', '')
                    
                    # Validar CEP (8 dígitos numéricos)
                    if len(cep_limpo) == 8 and cep_limpo.isdigit():
                        try:
                            cursor.execute(
                                'INSERT OR REPLACE INTO ceps (cep, segmento) VALUES (?, ?)', 
                                (cep_limpo, segmento)
                            )
                            linhas_processadas += 1
                            
                            # Mostrar progresso
                            if linhas_processadas % 1000 == 0:
                                print(f"📊 Processados: {linhas_processadas:,} CEPs...")
                                
                        except sqlite3.Error as e:
                            print(f"⚠️  Erro na linha {linha_num}: {e}")
                            linhas_ignoradas += 1
                    else:
                        if linha_num <= 10:  # Mostrar apenas os primeiros erros
                            print(f"⚠️  CEP inválido na linha {linha_num}: '{cep_original}' → '{cep_limpo}'")
                        linhas_ignoradas += 1
                else:
                    print(f"⚠️  Linha {linha_num} com formato inválido: {linha}")
                    linhas_ignoradas += 1
        
        # Salvar todas as mudanças
        conn.commit()
        
        # Estatísticas finais
        cursor.execute('SELECT COUNT(*) FROM ceps')
        total_ceps = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(DISTINCT segmento) FROM ceps')
        total_segmentos = cursor.fetchone()[0]
        
        print(f"\n✅ CONVERSÃO CONCLUÍDA!")
        print(f"📊 CEPs processados: {linhas_processadas:,}")
        print(f"⚠️  Linhas ignoradas: {linhas_ignoradas:,}")
        print(f"💾 Total no banco: {total_ceps:,}")
        print(f"🎯 Segmentos únicos: {total_segmentos}")
        
        if total_ceps > 0:
            # Mostrar exemplos
            print(f"\n📋 Primeiros 5 CEPs:")
            cursor.execute('SELECT cep, segmento FROM ceps ORDER BY cep LIMIT 5')
            for cep, segmento in cursor.fetchall():
                print(f"   {cep} → Segmento {segmento}")
            
            # Distribuição por segmento
            print(f"\n📈 Distribuição por segmento:")
            cursor.execute('''
                SELECT segmento, COUNT(*) as total 
                FROM ceps 
                GROUP BY segmento 
                ORDER BY CAST(segmento AS INTEGER)
            ''')
            for segmento, total in cursor.fetchall():
                print(f"   Segmento {segmento}: {total:,} CEPs")
            
            # Teste com CEPs do seu exemplo
            print(f"\n🧪 TESTES:")
            ceps_teste = ['32486170', '32486172', '32486174', '32486250']
            for cep_teste in ceps_teste:
                cursor.execute('SELECT segmento FROM ceps WHERE cep = ?', (cep_teste,))
                resultado = cursor.fetchone()
                if resultado:
                    print(f"✅ CEP {cep_teste} → Segmento {resultado[0]}")
                else:
                    print(f"⚠️  CEP {cep_teste} não encontrado")
        else:
            print("❌ Nenhum CEP foi processado! Verifique o formato do arquivo.")
        
        conn.close()
        
        if total_ceps > 0:
            print(f"\n�� SUCESSO! Arquivo '{arquivo_db}' criado com {total_ceps:,} CEPs!")
            print(f"🚀 Sua API já pode usar o novo banco!")
        else:
            print(f"\n❌ FALHA! Banco criado mas está vazio.")
        
        return total_ceps > 0
        
    except Exception as e:
        print(f"💥 Erro inesperado: {e}")
        return False

if __name__ == "__main__":
    converter_csv_para_db()