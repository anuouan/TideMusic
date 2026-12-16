@echo off
chcp 65001 >nul
setlocal

REM ============================================
REM  TideMusic 音乐源（NetEase API）
REM  启动本仓库内的 music-api 服务
REM ============================================

set "API_DIR=%~dp0music-api"

if not exist "%API_DIR%\app.js" (
    echo 错误: 找不到 music-api，请确认目录存在: %API_DIR%
    pause
    exit /b 1
)

if not exist "%API_DIR%\node_modules" (
    echo 首次运行，正在安装依赖...
    pushd "%API_DIR%"
    call npm install --no-audit --no-fund
    popd
)

cd /d "%API_DIR%"

set "HOST=0.0.0.0"
set "PORT=3001"

echo ========== NetEase 音乐 API ==========
echo 目录: %API_DIR%
echo 监听: http://0.0.0.0:3001
echo 本机: http://127.0.0.1:3001
echo USB 真机: 先跑 start-device-debug.bat，手机访问 http://127.0.0.1:3001
echo.
echo 关闭此窗口即停止服务。
echo.

node app.js
pause
