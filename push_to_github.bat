@echo off
chcp 65001 >nul
cd /d E:\ppt\agent-flow

echo ============================================
echo   Agent Flow — 推送到 GitHub
echo ============================================
echo.

git remote set-url origin https://github.com/jd9009688-git/agent-flow.git
git branch -M master
git push -u origin master

echo.
echo ============================================
echo   推送完成!
echo   仓库地址: https://github.com/jd9009688-git/agent-flow
echo ============================================
pause
