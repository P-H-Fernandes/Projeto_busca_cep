@echo off
REM Vai para a pasta do backend
cd /d C:\Users\pedro\Desktop\Busca_CEP\Projeto_busca_cep\backend

REM Ativa o ambiente virtual
call venv\Scripts\activate

REM Inicia o servidor FastAPI com uvicorn
start cmd /k "python -m uvicorn main:app --reload"

REM Aguarda alguns segundos para garantir que o servidor subiu
timeout /t 3 > nul

REM Abre o frontend no navegador padrão
start http://127.0.0.1:8000/index.html
