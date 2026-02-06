# 一键开门程序

这个项目包含了两种使用方式：
1. **Python 脚本**：在电脑上直接运行开门。
2. **手机 App 源码**：基于 React Native (Expo)，可以在手机上运行或打包成 APK。

## 1. 使用 Python 脚本 (电脑版)

确保已安装 Python。

1. 打开终端 (Terminal/CMD)。
2. 运行以下命令安装依赖：
   ```bash
   pip install requests
   ```
3. 运行脚本：
   ```bash
   python kaimen.py
   ```
4. 如果看到 "=== 开门成功！ ==="，说明操作成功。

---

## 2. 手机 App (React Native / Expo)

由于环境限制，无法直接提供编译好的 APK 文件。但我为你准备了完整的手机 App 源码。你可以通过以下简单的步骤在手机上运行它，或者将其打包成 APK。

### 方法 A：直接在手机上运行 (推荐)

这种方法不需要打包 APK，只需安装一个预览应用即可，非常方便。

1. **电脑端准备**：
   - 确保安装了 [Node.js](https://nodejs.org/)。
   - 打开终端，进入 `kaimen_app` 目录：
     ```bash
     cd kaimen_app
     ```
   - 安装依赖：
     ```bash
     npm install
     ```
   - 启动项目：
     ```bash
     npx expo start
     ```
   - 此时终端会显示一个二维码。

2. **手机端准备**：
   - Android 手机：在应用商店下载并安装 **Expo Go**。
   - iOS 手机：在 App Store 下载并安装 **Expo Go**。

3. **运行**：
   - 打开手机上的 Expo Go 应用。
   - 使用应用扫描电脑终端上的二维码。
   - 等待加载完成，即可看到开门按钮。

### 方法 B：打包成 APK 文件

如果你一定要生成独立的 APK 文件，需要使用 Expo 的云构建服务。

1. 注册一个 [Expo 账号](https://expo.dev/)。
2. 在终端安装 EAS CLI：
   ```bash
   npm install -g eas-cli
   ```
3. 登录账号：
   ```bash
   eas login
   ```
4. 配置构建：
   ```bash
   eas build:configure
   ```
5. 开始构建 APK (Android)：
   ```bash
   eas build -p android --profile preview
   ```
   *注意：这需要排队等待云端构建，完成后会提供下载链接。*
