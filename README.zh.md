<!-- AI-Pet-Car — Home page: meet the AI pet car -->

<p align="right"><a href="README.md"><img src="assets/deco/lang-zh.svg" alt="中文 · Switch to English" height="38"></a></p>

<div align="center">

<img src="assets/home/banner.svg" alt="AI 电子宠物小车：会聊天、会做表情、会到处跑的桌面小伙伴" width="100%">

**你跟它说话，它用声音回答你，屏幕上的表情跟着变；你说「转个圈」，它就真的转。**<br>
<sub>ESP32-S3 · C + FreeRTOS · 大模型对话 ｜ 从零做起，全过程都记在这个仓库里</sub>

[📖 图解](docs/README.zh.md) &nbsp;·&nbsp; [🗺️ 计划](plan/README.zh.md) &nbsp;·&nbsp; [🛒 采购](bom/README.zh.md) &nbsp;·&nbsp; [🔌 硬件](hardware/README.zh.md) &nbsp;·&nbsp; [📅 每日记录](journal/README.zh.md) &nbsp;·&nbsp; [📚 学习](study/README.zh.md)

</div>

## 👀 认识一下它

<img src="assets/home/anatomy.svg" alt="认识小车：麦克风是耳朵，屏幕是脸，喇叭是嘴巴，电机是腿，电池是肚子，ESP32-S3 是大脑，真正思考的部分在电脑上的大模型" width="100%">

## 💬 它怎么听懂你

<img src="docs/img/how-it-talks.svg" alt="一次对话：你说话，小车录音发给电脑，电脑识别、思考、合成，小车开口、换表情、动起来" width="100%">

<sub>还想看硬件怎么连、程序怎么分工 → [📖 图解](docs/README.zh.md)。整体思路参考开源项目「小智 AI」，代码全部自己写。</sub>

<a id="face"></a>

## 🎭 屏幕上住着谁

<div align="center">

| <img src="assets/characters/misaka/anim/01-idle.gif" alt="待机" width="110"> | <img src="assets/characters/misaka/anim/02-listen.gif" alt="听" width="110"> | <img src="assets/characters/misaka/anim/03-think.gif" alt="想" width="110"> | <img src="assets/characters/misaka/anim/04-talk.gif" alt="说" width="110"> | <img src="assets/characters/misaka/anim/05-happy.gif" alt="开心" width="110"> | <img src="assets/characters/misaka/anim/24-railgun.gif" alt="放电" width="110"> |
| :-: | :-: | :-: | :-: | :-: | :-: |
| 待机 | 听 | 想 | 说 | 开心 | 放电 |

<sub>她听你说话、想一想、再开口，心情都写在脸上。一共 24 个表情，都在 [🎭 屏幕上的角色](assets/characters/README.zh.md)；把她放进小车是[第 2 关](plan/2-face.zh.md)的事。</sub>

</div>

<a id="now"></a>

## 🚦 现在到哪了

<!-- 小车每往前一格，只改下面这一行的文件名：at-start → at-1 → at-checkout → at-2 → at-3 → at-4 → at-5 → at-6 → at-7 → at-8 → finished -->
<img src="assets/home/roadmap/at-start.svg" alt="小车路线图：八关加一个检查站，现在还没出发，等主控板到货" width="100%">

<div align="center">

| 📍 小车 | 🛒 元件 | 📚 边学边做 |
| :-: | :-: | :-: |
| 准备中，主控板和数据线一到就开[第 1 关](plan/1-light.zh.md) | 电机、驱动、跳线已到；[主控、屏幕在路上](bom/orders.zh.md)，麦克风、功放补发中 | [C 入门](study/01-c-basics/README.zh.md)，5 门里的第 1 门 |

<sub>每周日更新一次 · 八关怎么分的看 [🗺️ 计划](plan/README.zh.md) · 每天做了什么看 [📅 打卡墙](journal/README.zh.md#wall)</sub>

</div>

## 🧭 仓库地图

<img src="assets/home/repo-map.svg" alt="仓库地图：docs 图解，plan 计划，bom 采购，hardware 硬件，firmware 固件，server 服务，journal 记录，study 学习，assets 图库" width="100%">

<a id="results"></a>

## 🏆 成绩单

<div align="center">

| ⏱️ 说话到开始回复 | 🎮 支持的动作 | 🔋 续航 | 🎬 演示视频 |
| :-: | :-: | :-: | :-: |
| 待测 | 待测 | 待测 | 待拍 |

<sub>做到对应的那一关再填，要测哪些写在 [plan](plan/README.zh.md#show)。</sub>

</div>

<img src="assets/deco/footer.svg" alt="明天接着开" width="100%">

<div align="center">
<sub>插图都是为这个项目用代码画的，脚本在 <a href="assets/src/README.zh.md">assets/src</a>。屏幕上的角色是非商用的同人渲染：<a href="assets/characters/misaka/README.zh.md#credits">来源和授权</a>。</sub>
</div>
