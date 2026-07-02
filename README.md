# 🖱️ Mouse Mover - Python PySide6 Desktop App

A lightweight and modern **Windows desktop automation tool** built using **Python, PySide6, and PyAutoGUI**.  
It moves the mouse in a smooth circular motion and keeps the system active during long-running tasks like monitoring logs, downloads, presentations, or development work.

---

## ⚠️ Disclaimer

This project is created for **legitimate productivity and development use cases only**, such as:
- Monitoring logs
- Preventing sleep during long tasks
- Presentations or demos

Use responsibly and ensure compliance with your organization’s IT policies.

---

## ✨ Features

- Modern PySide6 GUI interface
- Smooth circular mouse movement animation
- Start / Stop controls
- Visual animated ring indicator
- Lightweight and fast execution
- No background services or installations required
- Windows compatible

---

## 🖼️ Screenshot

![alt text](image.png)
---

## 📦 Requirements

- Python 3.10 or above
- Windows OS
- PySide6
- PyAutoGUI

---

## 🔧 Installation

### 1. Clone Repository
```bash
git clone https://github.com/yourusername/mouse-mover.git
cd mouse-mover
2. Install Dependencies
pip install -r requirements.txt

OR install manually:

pip install PySide6 pyautogui
▶️ How to Run
python mouse_move.py
📁 Project Structure
MouseMover/
│
├── mouse_move.py
├── requirements.txt
├── README.md
├── LICENSE
└── images/
    └── screenshot.png
⚙️ How It Works
Launch the application
Click Start
UI ring animation begins
Mouse moves in a circular orbit
Cycle repeats until stopped manually