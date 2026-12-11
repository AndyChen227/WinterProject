<p align="right"><a href="README.md"><img src="../../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../README.en.md) › [📚 Study](../README.en.md) › 02 · Advanced C</sub>

# 📗 02 · Advanced C

> Pointers, memory, structs, bitwise operations. The core of embedded interviews; almost always asked.

| 🗓️ When | 🎬 Course | 🎯 Done when |
| --- | --- | --- |
| Winter break week 1 | CS50 Week 4 · Memory<br>CS50 Week 5 · Data Structures | Write a singly linked list with pointers (insert, delete, search)<br>Set, clear, toggle, and read a single bit with bitwise ops |

## 📒 Notes

| # | Topic | Note | Code | Date | Mastery |
| :-: | --- | :-: | :-: | :-: | :-: |
| | <sub>No notes yet; add a row here after finishing the first topic</sub> | | | | |

<sub>✍️ Start a new note by copying the [note template](../NOTE_TEMPLATE.md), then add a row to this table. Full flow on the [Study page](../README.en.md#flow).</sub>

## 🧠 Topics

### Pointers
- [ ] Addresses, `&` and `*`
- [ ] How pointers relate to arrays, pointer arithmetic
- [ ] Pointers as function parameters (for "pass by reference", e.g. `swap`)
- [ ] Pointers to pointers
- [ ] Function pointers, callbacks
- [ ] Combinations of `const` and pointers (`const int *p` / `int *const p`)
- [ ] Wild pointers, null pointers, dangling pointers

### Memory
- [ ] Memory regions: stack, heap, global/static, code
- [ ] `malloc` / `calloc` / `free`, memory leaks
- [ ] `sizeof` and struct alignment (padding)

### Structs and other types
- [ ] `struct`, struct pointers, `->`
- [ ] `typedef`
- [ ] `union`, `enum`
- [ ] Bit fields

### Bitwise operations
- [ ] `&` `|` `^` `~` `<<` `>>`
- [ ] Set / clear / toggle / read a single bit
- [ ] Masks
- [ ] Big-endian vs. little-endian

### Keywords and the preprocessor
- [ ] `volatile`: why variables shared with interrupts need it
- [ ] What `static` means on functions and global variables
- [ ] `extern`
- [ ] Function-like macros and their pitfalls (parentheses, side effects)
- [ ] Conditional compilation `#if` / `#ifdef`

## 💪 Practice ideas

Singly linked list, dynamic array, storing student records in structs and sorting them, simulating the configuration of an 8-bit register with bitwise ops.

---

<p align="center"><sub><a href="../01-c-basics/README.en.md">← 📘 01 · C Basics</a> &nbsp;·&nbsp; <a href="../README.en.md">📚 Study</a> &nbsp;·&nbsp; <a href="../03-esp32-basics/README.en.md">🔌 03 · ESP32 Basics →</a></sub></p>
