@echo off
set EAS_NO_VCS=1
chcp 65001 > nul
echo ==========================================
echo           开始构建 APK 文件
echo ==========================================
echo.

echo 正在尝试登录 Expo...
(
echo thesharkxx
echo mhj123456
) | eas login

echo.
echo === 开始构建 APK ===
echo.
echo [重要提示] 
echo 1. 接下来程序会询问是否生成新的 Keystore (密钥库)。
echo 2. 请直接按键盘上的 'Y' 键，然后回车。
echo 3. 如果询问其他问题，也请一律选 'Y' 或默认选项。
echo.
echo 正在启动构建程序...
echo.

eas build -p android --profile preview --no-wait

echo.
echo ==========================================
echo 如果上方显示 "Build details: https://expo.dev/..." 
echo 请复制链接到浏览器查看进度和下载 APK。
echo.
echo 如果构建失败，请检查网络或尝试手动登录。
echo ==========================================
pause
