@echo off
chcp 65001 > nul
echo ==========================================
echo        GitHub 代码上传助手
echo ==========================================
echo.
echo 由于 GitHub 安全升级，必须使用 Personal Access Token (PAT) 才能上传代码。
echo 密码验证已不再支持。
echo.
echo [1] 请先访问以下链接生成 Token (如果已有可跳过):
echo     https://github.com/settings/tokens/new?scopes=repo
echo     (确保勾选 'repo' 权限，生成后复制 Token)
echo.
set /p TOKEN="[2] 请在此处粘贴你的 GitHub Token 并回车: "

echo.
echo 正在配置远程仓库...
git remote remove origin 2>nul
git remote add origin https://wtc1069:%TOKEN%@github.com/wtc1069/kaimen.git

echo.
echo 正在推送代码...
git push -u origin main

echo.
if %errorlevel% == 0 (
    echo === 上传成功！ ===
) else (
    echo === 上传失败，请检查 Token 是否正确 ===
)
pause
