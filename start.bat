@echo off
setlocal enabledelayedexpansion

:: MC 一键开服器 - Windows 启动脚本

echo ========================================
echo   MC Server Launcher for Windows
echo ========================================
echo.

:: 检查 Python 是否安装
python --version >nul 2>&1
if errorlevel 1 (
    echo [Error] Python not found. Please install Python 3.8+
    echo Download: https://www.python.org/downloads/
    pause
    exit /b 1
)

:: 进入脚本所在目录
cd /d "%~dp0"

:: 运行主程序
echo Starting server manager...
python main.py

if errorlevel 1 (
    echo.
    echo [Error] Program failed. Please check the logs.
    pause
    exit /b 1
)

echo.
echo Thank you for using MC Server Launcher!
pause
