@echo off
chcp 65001 >nul
title MC 一键开服器

echo ================================================
echo      MC 一键开服器 - Windows 版本
echo ================================================
echo.

:menu
echo 请选择操作:
echo 1. 创建新服务器
echo 2. 配置服务器
echo 3. 下载服务器核心
echo 4. 启动服务器
echo 5. 停止服务器
echo 6. 查看服务器状态
echo 7. 退出
echo ================================================
echo.

set /p choice="请输入选项 [1-7]: "

if "%choice%"=="1" goto create_server
if "%choice%"=="2" goto configure_server
if "%choice%"=="3" goto download_server
if "%choice%"=="4" goto start_server
if "%choice%"=="5" goto stop_server
if "%choice%"=="6" goto show_status
if "%choice%"=="7" goto exit
goto menu

:create_server
echo.
echo --- 创建新服务器 ---
python src\ui.py --cli
goto menu

:configure_server
echo.
echo --- 配置服务器 ---
python src\ui.py --cli
goto menu

:download_server
echo.
echo --- 下载服务器核心 ---
python src\ui.py --cli
goto menu

:start_server
echo.
echo --- 启动服务器 ---
cd server
if exist *.jar (
    echo 正在启动服务器...
    java -Xmx2048M -Xms1024M -jar *.jar nogui
) else (
    echo 错误：未找到服务器 jar 文件！
    echo 请先下载服务器核心。
)
cd ..
goto menu

:stop_server
echo.
echo --- 停止服务器 ---
echo 请在服务器控制台输入 stop 命令
goto menu

:show_status
echo.
echo --- 服务器状态 ---
tasklist | findstr java
if %errorlevel% equ 0 (
    echo 状态：运行中
) else (
    echo 状态：已停止
)
goto menu

:exit
echo.
echo 感谢使用，再见!
timeout /t 2 >nul
exit /b 0
