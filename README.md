# Bling-Bang-Bang-Born ASCII Video Player

## 项目介绍

Bling-Bang-Bang-Born ASCII 视频播放器是一个将视频转换为ASCII字符动画并在Windows窗口中播放的应用程序。

基于经典bad-apple项目的核心原理，将命令行程序改造为现代化的Windows GUI应用，支持音画同步播放。

## 功能特点

- ASCII字符视频播放
- 音画同步播放
- 播放控制（播放/暂停/停止）
- 音量调节
- 帧率可调（15-60 FPS）
- 进度显示
- 现代化深色主题UI

## 系统要求

- Windows 10/11 系统
- 无需Python环境（已打包成exe）

## 使用说明

1. 进入 `dist\BlingBangBangBorn` 文件夹
2. 双击 `BlingBangBangBorn.exe` 运行
3. 点击"预加载"按钮加载视频
4. 点击"播放"按钮开始播放

## 项目结构

```
BlingBangBangBorn/
├── assets/          # 媒体资源
│   ├── audio.mp3    # 音频文件
│   └── video.mp4    # 视频文件
├── main.py          # 主程序入口
├── ascii_renderer.py    # ASCII渲染引擎
├── audio_player.py      # 音频播放模块
├── video_player.py      # 视频播放核心
├── requirements.txt     # Python依赖
└── build.py        # 打包脚本
```

## 开发说明

### 安装依赖

```bash
pip install -r requirements.txt
```

### 运行开发版本

```bash
python main.py
```

### 打包exe

```bash
python build.py
```