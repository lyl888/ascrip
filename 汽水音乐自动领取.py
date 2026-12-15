
import time

from ascript.ios.node import Selector
from ascript.ios import action


# ==============================
# 中间领取奖励检测
# ==============================

def check_mid_reward():

    mid_nodes = (
        Selector()
        .label("领取奖励")
        .parent()
        .parent()
        .child()
        .child()
        .find_all()
    )

    clicked = False

    for node in mid_nodes:

        label = node.label
        rect = node.rect

        print("[中间区域] 节点文字：", label)

        if label and "坚持退出" in label:

            print("[中间区域] 找到坚持退出，不点击")

        elif label and "领取奖励" in label:

            print("[中间区域] 找到领取奖励")

            x = int(rect.x + rect.width / 2)
            y = int(rect.y + rect.height / 2)

            action.click(x, y)

            print("[中间区域] 已点击领取奖励")

            clicked = True
            break

    return clicked


# ==============================
# 左上角领取成功检测
# ==============================

def check_success():

    node = (
        Selector()
        .label("领取成功")
        .parent()
        .child()
        .type("XCUIElementTypeOther")
        .child()
        .type("XCUIElementTypeImage")
        .find()
    )

    if not node:

        print("[领取成功] 未找到目标")
        return False

    rect = node.rect

    print("[领取成功] 找到目标")

    print("坐标：", [
        int(rect.x),
        int(rect.y),
        int(rect.right),
        int(rect.bottom)
    ])

    x = int(rect.x + rect.width / 2)
    y = int(rect.y + rect.height / 2)

    action.click(x, y)

    print("[领取成功] 已点击")

    return True


# ==============================
# 无限循环
# ==============================

print("[系统] 自动领取启动")

while True:

    try:

        # 1. 检测中间领取奖励
        check_mid_reward()

        # 2. 检测左上角领取成功
        check_success()

        # 3. 每秒检测一次
        time.sleep(1)

    except KeyboardInterrupt:

        print("[系统] 用户停止运行")
        break

    except Exception as e:

        print("[系统] 检测异常：", e)
        time.sleep(1)
