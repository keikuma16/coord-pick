"""NewMatch 用 自動ライク（右スワイプ / ボタンクリック）スクリプト。

get_coords.py で座標を調べ、下の設定を書き換えてから実行してください。
マウスを画面の四隅に動かす（FAILSAFE）か Ctrl+C でいつでも停止できます。
"""
import random
import time

import pyautogui

# ===================== 設定 =====================
MODE = "click"            # "click"（ライクボタン） or "drag"（右スワイプ）

LIKE_BUTTON = (1200, 800)  # click モード: ライクボタンの座標
SWIPE_START = (700, 500)   # drag モード: スワイプ開始座標
SWIPE_END = (1100, 500)    # drag モード: スワイプ終了座標
SWIPE_DURATION = (0.25, 0.5)  # ドラッグにかける秒数の範囲

MAX_COUNT = 30             # 最大実行回数
COUNTDOWN = 5              # 開始前カウントダウン秒
JITTER_MIN, JITTER_MAX = 5, 15   # 座標のランダムずれ(px)
WAIT_MIN, WAIT_MAX = 2.5, 6.5    # 各アクション後の待機秒
BREAK_EVERY = 10                 # 何回ごとに小休止するか
BREAK_MIN, BREAK_MAX = 10, 20    # 小休止の秒数
# ================================================

pyautogui.FAILSAFE = True   # 画面四隅へマウス移動で即停止
pyautogui.PAUSE = 0.05


def jitter(point):
    """座標に ±JITTER_MIN〜JITTER_MAX px のずれを加える（x,y 独立）。"""
    def d():
        return random.randint(JITTER_MIN, JITTER_MAX) * random.choice((-1, 1))
    x, y = point
    return x + d(), y + d()


def do_action():
    if MODE == "click":
        x, y = jitter(LIKE_BUTTON)
        pyautogui.moveTo(x, y, duration=random.uniform(0.15, 0.4))
        pyautogui.click()
        return f"click ({x}, {y})"
    sx, sy = jitter(SWIPE_START)
    ex, ey = jitter(SWIPE_END)
    pyautogui.moveTo(sx, sy, duration=random.uniform(0.15, 0.4))
    pyautogui.dragTo(ex, ey, duration=random.uniform(*SWIPE_DURATION), button="left")
    return f"drag ({sx}, {sy}) -> ({ex}, {ey})"


def main():
    reason = "最大回数に到達"
    done = 0
    try:
        for i in range(COUNTDOWN, 0, -1):
            print(f"開始まで {i} 秒... アプリ画面にフォーカスしてください")
            time.sleep(1)

        for n in range(1, MAX_COUNT + 1):
            detail = do_action()
            done = n
            wait = random.uniform(WAIT_MIN, WAIT_MAX)
            print(f"[{n}/{MAX_COUNT}] {detail} / 待機 {wait:.1f}s")
            if n == MAX_COUNT:
                break
            time.sleep(wait)
            if n % BREAK_EVERY == 0:
                rest = random.uniform(BREAK_MIN, BREAK_MAX)
                print(f"  --- 小休止 {rest:.1f}s ---")
                time.sleep(rest)
    except KeyboardInterrupt:
        reason = "Ctrl+C による中断"
    except pyautogui.FailSafeException:
        reason = "FAILSAFE 発動（マウスが画面の隅に移動）"
    except Exception as e:  # noqa: BLE001
        reason = f"エラー: {e!r}"
    finally:
        print(f"終了: {done} 回実行 / 理由: {reason}")


if __name__ == "__main__":
    main()
