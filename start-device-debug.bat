@echo off
chcp 65001 >nul
setlocal

REM ============================================
REM  TideMusic 真机调试：USB 反向代理
REM  作用：让手机通过 127.0.0.1:3000 访问电脑上的音乐源
REM  用法：手机 USB 连上后双击本文件
REM ============================================

REM 固定使用 Android SDK 的 adb（与 HBuilderX 配置保持一致，避免多 server 冲突）
set "ADB=D:\software\android\android_sdk\platform-tools\adb.exe"

if not exist "%ADB%" (
    echo 错误: 找不到 adb: %ADB%
    pause
    exit /b 1
)

set "SERIAL=%~1"
if "%SERIAL%"=="" (
    for /f "tokens=1" %%d in ('"%ADB%" devices ^| findstr /r "device$"') do set "SERIAL=%%d"
)

if "%SERIAL%"=="" (
    echo 错误: 未检测到设备，请确认 USB 调试已开启。
    pause
    exit /b 1
)

echo ============================================
echo  设备: %SERIAL%
echo ============================================
echo.

echo [1/2] 建立反向代理 tcp:3000 ^(音乐源^) ...
"%ADB%" -s %SERIAL% reverse tcp:3000 tcp:3000
if errorlevel 1 (
    echo 错误: adb reverse 失败
    pause
    exit /b 1
)

echo [2/2] 验证手机能否访问音乐源 ...
"%ADB%" -s %SERIAL% shell "curl -s -m 8 -o /dev/null -w 'device -> 127.0.0.1:3000  HTTP %%%%{http_code}\n' 'http://127.0.0.1:3000/personalized?limit=1'"

echo.
echo 当前反向代理:
"%ADB%" -s %SERIAL% reverse --list

echo.
echo 完成。现在在 HBuilderX 里「运行 -> 运行到手机或模拟器」即可。
echo 注意: 拔插 USB 或重启 adb 后需重新运行本脚本。
echo.
pause
