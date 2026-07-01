@echo off
title 444Tool Launcher - fsociety
:: Esto fuerza a que se abra como Administrador para que funcione el WiFi Kicker
net session >nul 2>&1
if %errorLevel% == 0 (
    echo [OK] Privilegios de administrador confirmados.
) else (
    echo [!] ERROR: Tienes que darle click derecho y "Ejecutar como administrador"
    pause
    exit
)

:: Cambia '444Tool.py' por el nombre exacto de tu archivo de Python
python 444Tool.py
pause