<p align="right"><a href="01-hello-c.md"><img src="../../../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../../README.en.md) › [📚 Study](../../README.en.md) › [📘 01 · C Basics](../README.en.md) › Notes</sub>

# 01 · Hello, C: write, compile, run

`🗓️ 2026-11-26` · `🎬 CS50 Week 1` · `★★★☆☆` · [`💾 01-hello-c.c`](../code/01-hello-c.c)

> [!NOTE]
> **In one line**: The computer can't read C code directly; a compiler first has to translate it into machine code before it can run. So it's always **write → save → `make` → run**.

<img src="img/01-write-compile-run.en.svg" alt="Write → compile → run: hello.c goes through make to become the program hello, which you run with ./hello" width="100%">

## 🧠 Key points

**1. Source code and the program are two different files.** `hello.c` is the recipe for humans; `hello` is the finished dish. Change the recipe and you have to cook it again to taste the new flavor.

**2. Three commands cover the whole trip.**

| Command | What it does |
| --- | --- |
| `code hello.c` | Opens `hello.c` in the editor (creates it if it doesn't exist) |
| `make hello` | **Compile**: translates `hello.c` into the program `hello`. No output at all means success |
| `./hello` | **Run**: `.` is the current folder, so `./hello` runs the `hello` that's right here |

<sub>Two more while I'm at it: `clear` clears the screen, `ls` lists what's in the current folder.</sub>

**3. What a C program looks like.**

| Code | Meaning |
| --- | --- |
| `#include <stdio.h>` | Borrows the `stdio` library, which contains `printf`. Similar to Python's `import` |
| `int main(void)` | A program always starts running at `main`. `int` means it hands back an integer when it ends; `void` means it takes no input |
| `{ }` | Wraps what `main` should do, like indentation in Python |
| `printf("...");` | Prints the text inside the double quotes to the screen |
| `\n` | Newline. Without it, the terminal's `$` ends up stuck right after the output |
| `;` | End of a statement. Every statement must end with one |

**4. Two kinds of comments**: `// single-line` and `/* multi-line */`. The compiler ignores them; they're for humans.

**5. Read the first error first.** `hello.c:5:29: error: ...` means "error at line 5, character 29 of `hello.c`". Later errors are often knock-on effects of the first one.

## 💻 Code

```c
#include <stdio.h>  // borrow the printf tool

int main(void)  // a program always starts running at main
{
    printf("hello, world\n");  // print one line of text; \n is a newline
}
```

## 🐛 Pitfalls I hit

| Symptom | Cause | Fix |
| --- | --- | --- |
| `error: unexpected character <U+FF1B>` | Typed the semicolon as a **Chinese full-width "；"**; C only accepts the ASCII `;` | Switch to an English input method when coding |
| `error: unknown type name 'h'` | Meant to type in the terminal, but the cursor was still in the editor, so an extra `h` ended up in the code | Check where the cursor is blinking before typing |
| Orange warning `hello.c has changed` | Changed the code and ran it **without re-running `make`**, so the old program ran | Always `make` before `./hello` after editing |
| `./hello` still runs after `make` fails | A failed compile doesn't produce a new program, so the last successful old version runs | Fix all errors first, until `make` prints nothing |
| Output is `hello, world$` | Left out `\n`, so no newline | Add `\n` at the end, inside the quotes |
| Page says Rebuilding codespace | cs50.dev shuts down after about 30 minutes idle and is restarting when you return | Wait a few minutes; files are not lost |

## 🔌 How it's used in embedded

Exactly the same flow, with one extra step: "flash it onto the chip". On the ESP32 it's: write `.c` → `idf.py build` (compile) → `idf.py flash` (flash) → `idf.py monitor` (see output). The chip has no screen, so whatever `printf` prints is sent back to the computer over the serial port and shown there.

## ✅ Self-check

<details>
<summary>❓ If you edit hello.c and then run ./hello right away, what do you see? Why?</summary>

You still see the **old** output. `./hello` runs the program from the last compile; changing the source code doesn't update it automatically. You have to run `make hello` again.

</details>

<details>
<summary>❓ What does a compiler do? What's the difference between source code and an executable?</summary>

The compiler translates human-written **source code** (text, `hello.c`) into **machine code** the CPU can run directly (binary, `hello`). Source code is for people to read and edit; the executable is for the machine to run.

</details>

---

<p align="center"><sub><a href="../README.en.md">↩ Back to 📘 01 · C Basics</a></sub></p>
