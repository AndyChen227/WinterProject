# 给 AI 助手的仓库规则

这个仓库记录 Chan 做「AI 电子宠物小车」的全过程。**小车是主角**；`study/` 里的课程笔记和刷题是配角，写得简略。文档以中文为正本；提交标题和每个 README 第一行的注释用简短的英语。

## 中英双语

给外国老师看，所以**默认显示英文**，每份文档旁边有一份中文版。**中文是正本，Chan 只读只改中文；英文由 Claude 翻译和同步。**

| 规矩 | 怎么做 |
| --- | --- |
| 文件名 | 英文是 `foo.md`（GitHub 打开文件夹默认显示它），中文是旁边的 `foo.zh.md`。图反过来：中文 `xxx.svg`，英文 `xxx.en.svg`（`build.py` 自动画两遍） |
| 下文说的文件 | 下面提到的 `README.md`、`bom/orders.md` 这类文件名，Chan 要看要改的是同名的 `.zh.md`，英文 `.md` 跟着同步 |
| 切换按钮 | 每页最上面（第一行注释下面）一行 `<p align="right">`，英文页放 `assets/deco/lang-en.svg` 链到 `.zh.md`，中文页放 `lang-zh.svg` 链回英文 |
| 链接 | 中文页里的链接指向中文页（`README.zh.md`、`1-light.zh.md`，文件夹也写到 `README.zh.md`）和中文图；英文页指向英文页和 `.en.svg`；代码、模板照旧 |
| 同步 | 改中文的同一次提交里，把对应的英文 `.md` 一起改掉，内容一一对应，不多不少 |
| 不翻的 | 这份 `CLAUDE.md`、`TEMPLATE.md` / `NOTE_TEMPLATE.md` 这些模板、代码 |
| 固定译名 | 关 = Level，检查站 · 验货 = Checkpoint · Parts Check，模块 = module，八关名字见 `assets/src/en.py` 里的「第 N 关 · …」 |

## 什么放哪

| 文件夹 | 放什么 | 不放什么 |
| --- | --- | --- |
| `README.md` | 小车的门面：它是什么、怎么工作、现在到哪一关 | 细节 |
| `docs/` | 图解：一页一张图，讲清一件事；术语表 | 待办、进度 |
| `plan/` | 八关加一个检查站「验货」，一关一页：目标、关卡图、清单、过关标准、坑 | 每天的流水账 |
| `bom/` | `README.md` 只写买什么、多少钱、干嘛用；`orders.md` 下单和到货；`tools.md` 工具；`details.md` 其余细节 | 接线 |
| `hardware/` | 供电图；`wiring/` 接线图和引脚表；以后的 `chassis/`、`pcb/` | 元件价格 |
| `firmware/` | 小车上的 ESP-IDF 工程（C + FreeRTOS） | 为了学外设写的小实验（放 `study/03-esp32-basics/code/`） |
| `server/` | 电脑上的 Python AI 服务 | 任何 API key |
| `journal/` | 每日记录，一周一页；`pitfalls/` 踩坑记录，一个问题一篇 | |
| `study/` | 五门课的笔记和练习代码、`leetcode/` | CS50 problem set 的答案 |
| `assets/` | 到处都用的图（首页图、贴纸、分隔线）和 `src/` 画图脚本 | 只有一页用的图（放那一页旁边的 `img/`） |

## 同步今天的内容

用户说「同步一下」「记一下今天」时，按这三步做完：

1. **放好**：产出放进上表对应的文件夹。照片放 `journal/年-月/img/`，文件名 `月-日-说明.jpg`。
2. **记一格**：在 `journal/年-月/周一_周日.zh.md` 里加当天那一段（没有这周的文件就复制 `journal/TEMPLATE.md`；文件夹看周一在哪个月）。只写做了什么、卡在哪、明天干嘛，每条一行。然后在 `journal/README.md` 的打卡墙里填当天那一格。
3. **顺手更新**：`plan/` 当前那一关的清单打勾；买了东西改 `bom/orders.md`；接线变了改 `hardware/wiring/README.md`；值得展开的坑在 `journal/pitfalls/` 新开一篇并在它的索引表加一行。
4. **英文跟上**：上面改到的每个中文文件，对应的英文 `.md` 同步改（新的一周文件也要新建英文版）。

每周日再多做：写当周的「周日小结」，更新首页「现在到哪了」下面那张小表，更新 `study/README.md` 的进度表。

## 每个状态只有一个家

| 状态 | 只在这里改 |
| --- | --- |
| 小车现在在哪一关 | 首页 `README.md` 里路线图的文件名（`at-start` → `at-1` → `at-checkout` → `at-2` … `at-8` → `finished`）；中文 `README.zh.md` 和英文 `README.md` 两处一起改（英文用 `.en.svg`） |
| 每一关做了哪些 | `plan/` 里那一关页面上的勾 |
| 每一关叫什么、有多难 | 图上的字在 `assets/src/levels.py`，表里的字在 `plan/README.md`，改名字两处一起改 |
| 下单、到货、花了多少 | `bom/orders.md` |
| 实测数据 | 首页「成绩单」 |
| 课程和刷题进度 | `study/README.md` 和各课程页 |

## 八关怎么走

路线是八关加一个检查站，顺序和名字见 `plan/README.md`。三条规矩：

- **一关只学一样新东西**。上一关没做稳，不开下一关。
- **每关做完要有看得见、听得到的成果**，拍下来记进 `journal/`。
- **只把正在做的那一关写细**。后面几关的「详细步骤」留空，做到了再和用户一步一步补，一次只讲一步。

## 文档怎么写

- **多图少字**。能画成图或排成表的，不写成段落。一段话超过三行就该拆。
- **一个文件一个用途**。新内容先想清它归哪一页；宁可多一层文件夹，也不要把东西堆进一个长文件，或者在一层里平铺一堆文件。
- 每个文件夹的 `README.md` 是门面：第一行一句英文注释（这个文件夹是干嘛的）→ 面包屑 → 封面图 `img/cover.svg` → 内容 → 底部导航。
- 页内跳转用 `<a id="..."></a>`，不要依赖带 emoji 的标题自动生成的锚点。
- 不编数据：没测过写「待测」，没核实写「没核实」，推测写「推测」。价格、引脚号要有来源。
- 用词：统一叫「模块」（不叫板块）、「关」（第 1–8 关）。第 1、2 关之间那一站叫「检查站 · 验货」，不算关。

## 图

- 插图全部由 `assets/src/` 的脚本生成，改图就改脚本再运行 `python3 assets/src/build.py`，不要手改生成的 SVG。
- 风格是 **Google 式简约**：白底、大圆角、浅色块、细线，颜色只用谷歌蓝红黄绿（`kit.py` 的 `PAL`）。动画少而顺，用 Material 的缓动：小车眨眼、四色小点跳、小圆点沿箭头依次跑过去。不要粉嫩可爱，也不要霓虹、光效这类花哨的东西。
- 新图用 `kit.py` 里的配色和零件，保持一个风格。图里的中文要在 `en.py` 里有英文，`build.py` 会检查。SVG 的文字里不要放 emoji 字符（各系统显示不一样），用 `icons.py` 的图标。
- 贴纸只有六张（`hi go done think buy oops`），一页最多用一张。装饰靠封面、分隔线和图本身，不靠堆贴纸。
- 屏幕上的角色形象先不放。以后从网上下载素材时放 `assets/characters/`，旁边记下来源和授权。

## 提交

GitHub 的文件列表里，每个文件夹右边显示的是**最后一次改动它的提交标题**。所以标题要让人一眼看出「这个文件夹是什么 + 这次改了什么」：

- 格式：`<这个文件夹是什么>: <这次改了什么>`。简短的英语，一行，50 个字符以内。
- 冒号前面用下表里固定的词，不要写文件夹名本身（它就在左边）。
- 一次提交只动一个顶层文件夹，这样每一行的说明都对得上。
- 具体改了什么、为什么，写在标题下面的正文里，中文就行。

| 改了哪里 | 标题开头 | 改了哪里 | 标题开头 |
| --- | --- | --- | --- |
| `README.md` | `Home page:` | `hardware/` | `Wiring and power:` |
| `assets/` | `Artwork:` | `journal/` | `Daily log:` |
| `bom/` | `Parts list:` | `plan/` | `Roadmap:` |
| `docs/` | `Guide:` | `server/` | `AI service:` |
| `firmware/` | `Car firmware:` | `study/` | `Study notes:` |
| `CLAUDE.md` | `Repo rules:` | `.gitignore` | `Git ignore:` |

例如：

```
Daily log: Dec 8, soldered mic headers     # journal/
Parts list: Mouser order arrived           # bom/
Car firmware: face shows four emotions     # firmware/
```

## 不要做

- 不要把 CS50 problem set 的答案放进来（学术诚信政策不允许公开）。
- 不要提交 `.env` 或任何 API key。
- 不要提交大视频，传到 B 站 / YouTube 后只放链接。
- 不要替用户把还没做的事打勾，也不要把计划里的数字写成已经测到的结果。
- 不要提前把后面几关的「详细步骤」写满（见「八关怎么走」）。
