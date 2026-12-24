<!-- assets/characters/misaka/anim/ — 24 looping animations, one per expression, 240×320 GIF -->

<p align="right"><a href="README.zh.md"><img src="../../../deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../../../README.md) › [🎨 Artwork](../../../README.md) › [🎭 On-screen character](../../README.md) › [⚡ Misaka Mikoto](../README.md) › 🎬 Animations</sub>

# 🎬 24 looping animations

> One short animation per expression. The last frame leads back into the first, so each can loop forever.

| | |
| --- | --- |
| 📄 Format | GIF, 240 wide × 320 high, portrait |
| ⏱️ Speed | Made at 12 frames per second; in the GIF each frame lasts 80 ms |
| 🔁 Length | 36 frames each, about 3 seconds; Idle has 48 frames, about 4 seconds |
| 🏷️ File names | `number-name.gif`, matching the [stills](../still/README.md) one to one |
| 📦 Total | 24 animations, 876 frames, about 17 MB |

## 📋 What happens in each one

| | File | Expression | What happens | Symbol |
| :-: | --- | --- | --- | --- |
| <img src="01-idle.gif" alt="Idle" width="72"> | `01-idle.gif` | Idle | Breathes, shifts her weight slowly, blinks once |  |
| <img src="02-listen.gif" alt="Listening" width="72"> | `02-listen.gif` | Listening | Nods twice, as if saying "mm-hm" | Sound bars |
| <img src="03-think.gif" alt="Thinking" width="72"> | `03-think.gif` | Thinking | Chin on her hand, a slow head tilt, eyes close for a moment | Four hopping dots |
| <img src="04-talk.gif" alt="Talking" width="72"> | `04-talk.gif` | Talking | Mouth moves as she talks, her open hand beats twice |  |
| <img src="05-happy.gif" alt="Happy" width="72"> | `05-happy.gif` | Happy | A light laugh: shoulders lift, head tilts |  |
| <img src="06-sad.gif" alt="Sad" width="72"> | `06-sad.gif` | Sad | Sighs, head drops |  |
| <img src="07-sleepy.gif" alt="Sleepy" width="72"> | `07-sleepy.gif` | Sleepy | Nods off: head sinks slowly, then jerks back up | Zzz |
| <img src="08-angry.gif" alt="Angry" width="72"> | `08-angry.gif` | Angry | Breathes faster, flicks her head aside | Sparks |
| <img src="09-gentle.gif" alt="Gentle smile" width="72"> | `09-gentle.gif` | Gentle smile | Smiles with eyes closed, slow head tilt |  |
| <img src="10-wink.gif" alt="Wink" width="72"> | `10-wink.gif` | Wink | Two-finger salute from her brow, with a wink |  |
| <img src="11-surprised.gif" alt="Surprised" width="72"> | `11-surprised.gif` | Surprised | Leans back with a start, hand comes up | Exclamation mark |
| <img src="12-startled.gif" alt="Startled" width="72"> | `12-startled.gif` | Startled | Flinches, pupils shrink | "!?" |
| <img src="13-smug.gif" alt="Smug" width="72"> | `13-smug.gif` | Smug | Chin lifts slowly |  |
| <img src="14-serious.gif" alt="Serious" width="72"> | `14-serious.gif` | Serious | Clenches her fist and gives one firm nod |  |
| <img src="15-speechless.gif" alt="Speechless" width="72"> | `15-speechless.gif` | Speechless | A resigned sigh, shoulders sink | Sweat drop |
| <img src="16-hmph.gif" alt="Hmph" width="72"> | `16-hmph.gif` | Hmph | Turns her head away, chin up |  |
| <img src="17-shy.gif" alt="Shy" width="72"> | `17-shy.gif` | Shy | Scratches the back of her head, steals a glance at you |  |
| <img src="18-pout.gif" alt="Pout" width="72"> | `18-pout.gif` | Pout | Arms crossed, sniffs twice |  |
| <img src="19-cry.gif" alt="Tears" width="72"> | `19-cry.gif` | Tears | Wipes her tears twice |  |
| <img src="20-effort.gif" alt="Straining" width="72"> | `20-effort.gif` | Straining | Two pushes with gritted teeth, eyes squeezed shut on the second | Sparks |
| <img src="21-puzzled.gif" alt="Puzzled" width="72"> | `21-puzzled.gif` | Puzzled | Head tilts slowly, then straightens | Question mark |
| <img src="22-yawn.gif" alt="Yawn" width="72"> | `22-yawn.gif` | Yawn | Raises a fist to cover a yawn |  |
| <img src="23-love.gif" alt="Love" width="72"> | `23-love.gif` | Love | Hand on her chest, sways gently | Hearts |
| <img src="24-railgun.gif" alt="Railgun" width="72"> | `24-railgun.gif` | Railgun | Winds up, thrusts her fist forward, sparks flash | Sparks |

## 📐 Before they go on the car: the arithmetic

| | |
| --- | --- |
| One raw frame | 240 × 320 × 2 bytes (RGB565) ≈ 150 KB |
| All 876 frames | ≈ 134 MB |
| The main board's Flash | 32 MB (see [parts details](../../../../bom/details.md)) |
| So | They don't fit as they are. Either compress them, or do what [Level 2](../../../../plan/2-face.md) plans: draw the body once, then redraw only the eyes and mouth |
| Frames per second on the real screen | Not measured yet |

<sub>The numbers above are calculated, not measured.</sub>

<img src="../../../deco/divider.en.svg" alt="" width="100%">

<p align="center"><sub><a href="../still/README.md">← 🖼️ Stills</a> &nbsp;·&nbsp; <a href="../README.md">⚡ Misaka Mikoto</a> &nbsp;·&nbsp; <a href="../../src/README.md">🖌️ Scripts →</a></sub></p>
