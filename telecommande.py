import tkinter as tk
from ppadb.client import Client as AdbClient
import os
import subprocess

# Config
BG_COLOR = "#1a1a1a"
BTN_COLOR = "#333333"
TEXT_COLOR = "#ffffff"
ACCENT_COLOR = "#ff9900"
IP_TARGET = "192.168.1.165"  # A modifier selon votre Fire Stick

def connect_adb():
    try:
        base_path = os.path.dirname(__file__)
        adb_path = os.path.join(base_path, "platform-tools", "adb.exe")
        
        if not os.path.exists(adb_path):
            return None
        
        subprocess.run([adb_path, "start-server"], check=True, capture_output=True)
        client = AdbClient(host="127.0.0.1", port=5037)
        subprocess.run([adb_path, "connect", f"{IP_TARGET}:5555"], capture_output=True)
        return client.device(f"{IP_TARGET}:5555")
    except:
        return None

device = connect_adb()

def press(key_code):
    if device: device.shell(f"input keyevent {key_code}")

def launch_app(pkg):
    if device: device.shell(f"monkey -p {pkg} -c android.intent.category.LAUNCHER 1")

# UI Setup
root = tk.Tk()
root.title("Fire Remote Pro")
root.geometry("280x450")
root.configure(bg=BG_COLOR)

btn_style = {
    "bg": BTN_COLOR,
    "fg": TEXT_COLOR,
    "activebackground": "#444444",
    "activeforeground": "white",
    "font": ("Segoe UI", 10, "bold"),
    "borderwidth": 0,
    "cursor": "hand2"
}

# D-Pad
tk.Button(root, text="▲", **btn_style, command=lambda: press(19)).place(x=110, y=40, width=60, height=50)
tk.Button(root, text="◀", **btn_style, command=lambda: press(21)).place(x=40, y=100, width=60, height=50)
tk.Button(root, text="▶", **btn_style, command=lambda: press(22)).place(x=180, y=100, width=60, height=50)
tk.Button(root, text="▼", **btn_style, command=lambda: press(20)).place(x=110, y=160, width=60, height=50)

# Main Actions
ok_style = btn_style.copy()
ok_style["bg"] = ACCENT_COLOR
tk.Button(root, text="OK", **ok_style, command=lambda: press(23)).place(x=110, y=100, width=60, height=50)

tk.Button(root, text="BACK", **btn_style, command=lambda: press(4)).place(x=40, y=240, width=90, height=40)
tk.Button(root, text="HOME", **btn_style, command=lambda: press(3)).place(x=150, y=240, width=90, height=40)
tk.Button(root, text="PLAY / PAUSE", **btn_style, command=lambda: press(85)).place(x=40, y=290, width=200, height=40)

# Shortcuts
yt_style = btn_style.copy()
yt_style["bg"] = "#FF0000"
tk.Button(root, text="YouTube", **yt_style, command=lambda: launch_app("com.google.android.youtube.tv")).place(x=40, y=350, width=200, height=40)

root.mainloop()