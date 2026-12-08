@echo off
setlocal enabledelayedexpansion
title Mapa Escolar - Servidor de Desenvolvimento
color 0B

echo ========================================
echo   MAPA ESCOLAR - ALAGOAS
echo   Servidor de Desenvolvimento
echo ========================================
echo.

where npm >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERRO] O Node.js/npm nao esta instalado ou nao esta no PATH.
    echo        Instale o Node.js em: https://nodejs.org/
    echo.
    pause
    exit /b 1
)

rem Verifica se as dependencias estao instaladas
if not exist "node_modules" (
    echo [INFO] Instalando dependencias (npm install)...
    npm install
    if %errorlevel% neq 0 (
        echo [ERRO] Falha ao instalar dependencias.
        pause
        exit /b 1
    )
    echo.
)

echo [INFO] Node.js encontrado

echo [INFO] Verificando servidor na porta 5173...
powershell -NoProfile -Command "Get-NetTCPConnection -LocalPort 5173 -ErrorAction SilentlyContinue | Stop-Process -Id $_.OwningProcess -Force -ErrorAction SilentlyContinue" >nul 2>&1
timeout /t 2 >nul

echo.
echo [INFO] Iniciando servidor com: npm run dev
echo [INFO] O mapa ficara disponivel em: http://localhost:5173
echo.
echo Pressione Ctrl+C para parar o servidor.
echo ========================================
echo.

npm run dev

echo.
echo Servidor encerrado.
pause
