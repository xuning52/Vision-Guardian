# 🛡️ Vision-Guardian: yolov8n Anti-Sleep Assistant

[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**Vision-Guardian** 是一个基于 YOLOv8n 的轻量级守护程序，它通过摄像头智能监测你的状态，防止电脑在你埋头苦读或处理实验数据时意外进入休眠。

## ✨ 特性
- **智能检测**：利用yolov8识别你的脸是否在摄像头范围内，判断用户是否在位。
- **低功耗**：定时抓拍并立即释放摄像头，不占用持续算力。
- **隐形守护**：通过模拟虚拟按键（F15）重置系统计时器，不干扰日常输入。
- **摄像头调用容错**：内置摄像头占用检测与自动重试机制。

## 📦 快速开始
1. 环境准备 (推荐使用 Conda)
为了保持系统干净，建议创建一个虚拟环境：

```Bash
conda create -n vision_guardian python=3.9
conda activate vision_guardian
```
2. 安装依赖
```Bash
pip install -r requirements.txt
```
3. 启动守护
```Bash
python keep_awake.py
```
注意：首次运行时，程序会自动从 Ultralytics 官网下载 yolov8n.pt 权重文件（约 6MB），请确保网络畅通。

4. 日常使用：创建一键启动脚本 (Windows)
为了方便每天使用，你可以创建一个 `.bat` 批处理文件，以后只需双击即可启动程序。
在项目根目录下新建一个文本文档，命名为 `start_guardian.bat`（将后缀名从 `.txt` 改为 `.bat`）。
右键点击“编辑”，粘贴以下代码：
```bat
@echo off
title Vision-Guardian Assistant
echo ---------------------------------------
echo 🚀 正在启动 Vision-Guardian 守护程序...
echo ---------------------------------------

:: 1. 进入环境 (请根据你自己的 conda 环境名修改)
:: 如果使用的是 conda 环境：
call conda activate vision_guardian && python keep_awake.py

:: 如果你使用的是 venv 虚拟环境，请取消下面这行的注释并注释掉上面那行：
:: call .\venv\Scripts\activate.bat && python keep_awake.py

pause
```

## 🤝 贡献与交流
如果你有更好的想法（比如增加坐姿提醒功能），欢迎提交 Pull Request 或 Issue！

Author: xuning52
