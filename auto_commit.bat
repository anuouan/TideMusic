@echo off

setlocal EnableExtensions EnableDelayedExpansion

cd /d "%~dp0"

"%SystemRoot%\System32\chcp.com" 65001 >nul 2>&1



set "EXIT_CODE=0"



echo ========== 自动提交 ==========

echo 项目目录: %CD%

echo.



git rev-parse --is-inside-work-tree >nul 2>&1

if errorlevel 1 (

    echo 错误: 当前目录不是 Git 仓库。

    set "EXIT_CODE=1"

    goto :End

)



REM jzhk add start

echo [1/4] 暂存变更文件 (git add -A)...

REM jzhk add end

REM echo [1/3] 暂存变更文件 (git add -A)...

git add -A

if errorlevel 1 (

    echo 错误: git add 失败。

    set "EXIT_CODE=1"

    goto :End

)



git diff --cached --quiet

if not errorlevel 1 (

    echo 没有需要提交的更改，已跳过提交。

    REM jzhk add start

    goto :Pull

    REM jzhk add end

    REM goto :End

)



echo 已暂存文件:

git diff --cached --name-status

echo.



REM jzhk add start

echo [2/4] 输入提交说明...

REM jzhk add end

REM echo [2/3] 输入提交说明...

echo 提示: 提交说明格式为 [周X yyyy-MM-dd H:mm] 补充内容（] 后有空格）

echo.

set /p "EXTRA=补充内容（直接回车跳过）: "



REM 用 PowerShell 生成提交说明前缀 [周X yyyy-MM-dd H:mm]（] 后无空格）

for /f "usebackq delims=" %%p in (`powershell -NoProfile -ExecutionPolicy Bypass -Command "$w='周日','周一','周二','周三','周四','周五','周六';$n=Get-Date;Write-Host ('[{0} {1:yyyy-MM-dd} {2}]' -f $w[[int]$n.DayOfWeek],$n,$n.ToString('H:mm'))"`) do set "PREFIX=%%p"



if defined EXTRA (

    set "COMMIT_MSG=%PREFIX% %EXTRA%"

) else (

    set "COMMIT_MSG=%PREFIX%"

)



echo.

echo 最终提交说明: %COMMIT_MSG%

echo.

echo 按任意键提交，或关闭窗口取消...

pause >nul



git commit -m "%COMMIT_MSG%"

if errorlevel 1 (

    echo.

    echo 错误: git commit 失败。

    set "EXIT_CODE=1"

    goto :End

)



echo.

echo 提交成功。

git log -1 --oneline

echo.



REM jzhk add start

:Pull

echo [3/4] 拉取远程更新 (git pull origin master --rebase)...

REM jzhk add end

REM echo [3/3] 拉取远程更新 (git pull origin master --rebase)...

git pull origin master --rebase

if errorlevel 1 (

    echo.

    echo 错误: git pull 失败。

    set "EXIT_CODE=1"

    goto :End

)



echo.

echo 远程更新完成。

git status -sb

echo.



REM jzhk add start

echo [4/4] 推送到远程...

echo.

set /p "DO_PUSH=是否推送到远程? (Y/N，默认N): "

if /i not "!DO_PUSH!"=="Y" (

    echo 已跳过推送。

    goto :End

)



for /f "delims=" %%b in ('git rev-parse --abbrev-ref HEAD') do set "CUR_BRANCH=%%b"



echo.

echo 远程分支列表:

set "IDX=0"

set "DEFAULT_IDX="

for /f "tokens=*" %%r in ('git branch -r') do (

    set "RB=%%r"

    set "RB=!RB: =!"

    echo !RB! | findstr /C:"->" >nul

    if errorlevel 1 (

        if /i "!RB:~0,7!"=="origin/" (

            set "RB=!RB:origin/=!"

            set /a IDX+=1

            set "BRANCH_!IDX!=!RB!"

            if /i "!RB!"=="!CUR_BRANCH!" (

                set "DEFAULT_IDX=!IDX!"

                echo   [!IDX!] !RB!  ^(默认，当前本地分支^)

            ) else (

                echo   [!IDX!] !RB!

            )

        )

    )

)



if "!IDX!"=="0" (

    echo 错误: 未找到远程分支。

    set "EXIT_CODE=1"

    goto :End

)



if not defined DEFAULT_IDX (

    set "DEFAULT_IDX=1"

    echo.

    echo 提示: 当前本地分支 [!CUR_BRANCH!] 无同名远程分支，默认选 [1]。

)



echo.

set /p "SEL=选择编号 (直接回车用默认 [!DEFAULT_IDX!]): "

if "!SEL!"=="" set "SEL=!DEFAULT_IDX!"



set "PUSH_BRANCH="

call set "PUSH_BRANCH=%%BRANCH_!SEL!%%"

if not defined PUSH_BRANCH (

    echo 错误: 无效编号 [!SEL!]。

    set "EXIT_CODE=1"

    goto :End

)



echo.

echo 将执行: git push origin !PUSH_BRANCH!

echo 按任意键推送，或关闭窗口取消...

pause >nul



git push origin !PUSH_BRANCH!

if errorlevel 1 (

    echo.

    echo 错误: git push 失败。

    set "EXIT_CODE=1"

    goto :End

)



echo.

echo 推送成功。

git status -sb

echo.

REM jzhk add end



:End

pause >nul

exit /b %EXIT_CODE%
