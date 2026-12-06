# -*- coding: utf-8 -*-
"""八关 + 一个检查站：每一关叫什么、学什么、有多难。

路线图、台阶图、关卡卡片都从这里读，所以改名字只改这一处。
顺序就是做的顺序；plan/ 里的页面和这里一一对应。
"""

LEVELS = [
    # key   文件名里用（路线图 at-<key>.svg、卡片 level-<key>.svg）
    # tag   胶囊上的字          name  这一关的名字
    # l1 l2 路线图上的两行小字    skill 这一关只学的一样新东西
    # stars 难度（0 = 不算关）   color 这一关的主色
    dict(key="1", tag="第 1 关", name="会亮", l1="灯和按键", l2="串口打字", skill="GPIO", stars=1, color="green"),
    dict(key="checkout", tag="检查站", name="验货", l1="烧小智固件", l2="元件没坏", skill="不写代码", stars=0, color="gray"),
    dict(key="2", tag="第 2 关", name="有脸", l1="屏幕做表情", l2="会眨眼", skill="SPI", stars=2, color="blue"),
    dict(key="3", tag="第 3 关", name="会动", l1="前进后退", l2="原地转圈", skill="PWM", stars=2, color="purple"),
    dict(key="4", tag="第 4 关", name="会听会说", l1="录下声音", l2="再播出来", skill="I2S", stars=3, color="pink"),
    dict(key="5", tag="第 5 关", name="会聊天", l1="按住说话", l2="AI 回答你", skill="Wi-Fi", stars=3, color="yellow"),
    dict(key="6", tag="第 6 关", name="听指挥", l1="说转就转", l2="表情跟着变", skill="FreeRTOS", stars=4, color="blue"),
    dict(key="7", tag="第 7 关", name="下地跑", l1="装上电池", l2="满桌子跑", skill="供电", stars=3, color="orange"),
    dict(key="8", tag="第 8 关", name="像宠物", l1="喊名字就醒", l2="挑着做", skill="挑着学", stars=3, color="pink"),
]

BY_KEY = {lv["key"]: lv for lv in LEVELS}
REAL = [lv for lv in LEVELS if lv["stars"]]      # 真正的八关（不含检查站）
