"""現在のマウス座標をリアルタイム表示するヘルパー。Ctrl+C で終了。"""
import time

import pyautogui

print("マウスを目的の位置に動かしてください（Ctrl+C で終了）")
print(f"画面サイズ: {pyautogui.size()}")
try:
    while True:
        x, y = pyautogui.position()
        print(f"\rX: {x:5d}  Y: {y:5d}", end="", flush=True)
        time.sleep(0.1)
except KeyboardInterrupt:
    x, y = pyautogui.position()
    print(f"\n最後の座標: ({x}, {y})")
