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

    # 第一种：原来的识别方式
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

    # 第二种：新增识别方式
    if not node:

        node = (
            Selector(Selector.COMPLEX)
            .label("领取成功，关闭，按钮")
            .type("XCUIElementTypeOther")
            .find()
        )

    if not node:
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
# 直播间检测及退出
# ==============================

def check_live_room():

    # 检测是否存在更多直播
    live_node = (
        Selector(Selector.COMPLEX)
        .label("更多直播")
        .find()
    )

    if not live_node:

        return False

    print("[直播检测] 当前处于直播间")

    # 查找退出直播按钮
    exit_node = (
        Selector(Selector.COMPLEX)
        .label("退出直播")
        .trait("button")
        .find()
    )

    if not exit_node:

        print("[直播检测] 未找到退出直播按钮")
        return False

    print("[直播检测] 找到退出直播按钮")

    rect = exit_node.rect

    x = int(rect.x + rect.width / 2)
    y = int(rect.y + rect.height / 2)

    action.click(x, y)

    print("[直播检测] 已点击退出直播")

    return True


# ==============================
# 倒计时文字检测
# ==============================

def check_countdown():

    nodes = (
        Selector(Selector.COMPLEX)
        .type("XCUIElementTypeStaticText")
        .trait("staticText")
        .find_all()
    )

    for node in nodes:

        label = node.label

        if label and "秒后可领奖励" in label:

            print("[倒计时] " + label)

            return label

    return None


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

        # 3. 检测直播间并退出
        check_live_room()

        # 4. 检测领奖倒计时
        check_countdown()

        # 5. 每秒检测一次
        time.sleep(1)

    except KeyboardInterrupt:

        print("[系统] 用户停止运行")
        break

    except Exception as e:

        print("[系统] 检测异常：", e)
        time.sleep(1)
