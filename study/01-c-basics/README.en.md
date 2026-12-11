<p align="right"><a href="README.md"><img src="../../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../README.en.md) › [📚 Study](../README.en.md) › 01 · C Basics</sub>

# 📘 01 · C Basics

> Learn C's basic syntax: variables, loops, functions, arrays, strings.

| 🗓️ When | 🎬 Course | 🎯 Done when |
| --- | --- | --- |
| 2026.11 – mid-12<br>About 1 hour a day during finals | Harvard CS50 Week 1–3<br><sub>If the English gets hard, switch to Weng Kai's "C Programming" (《C 语言程序设计》)</sub> | Can write 20 easy problems on my own without looking at answers |

## 📒 Notes

| # | Topic | Note | Code | Date | Mastery |
| :-: | --- | :-: | :-: | :-: | :-: |
| 01 | Hello, C: write, compile, run | [📝](notes/01-hello-c.en.md) | [💾](code/01-hello-c.c) | 11-26 | ★★★☆☆ |
| 02 | Libraries, variables, and input/output | [📝](notes/02-input-output.en.md) | [💾](code/02-input-output.c) | 11-27 | ★★★☆☆ |

<sub>✍️ Start a new note by copying the [note template](../NOTE_TEMPLATE.md), then add a row to this table. Full flow on the [Study page](../README.en.md#flow).</sub>

## 🎓 CS50 mapping

| CS50 | Content | Topics below |
| --- | --- | --- |
| Week 1 · C | Types, conditionals, loops, `make`/compiling | Setup, basic syntax, control flow |
| Week 2 · Arrays | Arrays, strings, command-line arguments | Arrays and strings |
| Week 3 · Algorithms | Searching, sorting, recursion | Functions (recursion) |

<sub>Week 0 (Scratch) can be skipped, since you've written Python/Java.</sub>

## 🧠 Topics

### Setup
- [x] Compile and run `hello.c` from the command line (using the browser-based cs50.dev, nothing to install)
- [ ] Understand the compile → link → run process

### Basic syntax
- [ ] Variables and data types: `int` `char` `float` `double`, and how many bytes each takes (`sizeof`)
- [ ] Constants, `#define`
- [ ] Input/output: `printf` / `scanf` and format specifiers
- [ ] Operators: arithmetic, relational, logical, increment/decrement, precedence

### Control flow
- [ ] `if` / `else`, `switch`
- [ ] `for` / `while` / `do-while`
- [ ] `break` / `continue`

### Functions
- [ ] Definition, declaration, call, return value
- [ ] Parameters vs. arguments (pass by value)
- [ ] Local variables, global variables, `static`
- [ ] Recursion

### Arrays and strings
- [ ] 1D arrays, 2D arrays
- [ ] Arrays as function parameters
- [ ] Character arrays and strings, `'\0'`
- [ ] Common string functions: `strlen` `strcpy` `strcmp` `strcat`

### Multiple files
- [ ] How header files `.h` and source files `.c` split the work
- [ ] `#include` and include guards (`#ifndef`)

## 💪 Practice ideas

Write 2–3 small programs per topic and put them in `code/`, e.g.: temperature conversion, prime check, bubble sort, max of an array, string reversal, 9×9 multiplication table.

---

<p align="center"><sub><a href="../README.en.md">📚 Study</a> &nbsp;·&nbsp; <a href="../02-c-advanced/README.en.md">📗 02 · Advanced C →</a></sub></p>
