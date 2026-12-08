@echo off
chcp 65001 >nul
cd /d "%~dp0"
title Mapa Escolar - Vite dev

where node >nul 2>&1
if errorlevel 1 (
  echo Node.js nao encontrado. Instale o Node LTS em https://nodejs.org/
  pause
  exit /b 1
)

if not exist "node_modules" (
  echo Instalando dependencias...
  call npm install
  if errorlevel 1 pause & exit /b 1
)

echo Iniciando http://localhost:5173
call npm run dev
pause
