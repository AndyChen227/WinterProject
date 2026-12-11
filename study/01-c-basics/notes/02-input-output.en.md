<p align="right"><a href="02-input-output.md"><img src="../../../assets/deco/lang-en.svg" alt="English · 切换到中文" height="38"></a></p>

<sub>[🏠 Home](../../../README.en.md) › [📚 Study](../../README.en.md) › [📘 01 · C Basics](../README.en.md) › Notes</sub>

# 02 · Libraries, variables, and input/output

`🗓️ 2026-11-27` · `🎬 CS50 Week 1` · `★★★☆☆` · [`💾 02-input-output.c`](../code/02-input-output.c)

> [!NOTE]
> **In one line**: A library is functions someone else already wrote; after `#include` you can use them. What the user types goes into a **typed variable**, then `printf` prints it through placeholders.

<img src="img/02-variable-box.en.svg" alt="A variable is a typed box: the return value goes into the variable, then printf fills the values into the placeholders in order" width="100%">

## 🧠 Key points

**1. Library = a bunch of ready-made functions you can use directly.**

| Header | What's inside | Source |
| --- | --- | --- |
| `stdio.h` | Input/output: `printf` | Built into C |
| `string.h` | String handling: `strlen` | Built into C |
| `math.h` | Math: `sqrt`, `pow` | Built into C |
| `cs50.h` | Reading input: `get_string`, `get_int`, plus the `string` type | CS50 course only |

**2. A header file (`.h`) is the library's "table of contents".** It holds function **declarations**: it only says how to use a function, not how it's implemented:

```c
int get_int(string prompt);
// return type  function name  (parameters)
```

The real code lives in another, already-compiled file, and the last step of compiling **links** it in. Without `#include`, the compiler doesn't know the function exists.

**3. Variable = a typed box.** The form is `type name = value;`, **read right to left**:

```c
string answer = get_string("what's your name? ");
```

First `get_string` is called (what's in the parentheses is the **argument**) → after the user types, it hands back a **return value** → `=` puts it into the box named `answer`. `=` means **assignment**, not "equals". Unlike Python, C requires you to write out the variable's type.

**4. Types, read functions, and placeholders come in sets.**

| Type | Holds | Read with | Placeholder | Size <sub>cs50.dev</sub> |
| --- | --- | --- | :-: | :-: |
| `char` | One character `'y'` | `get_char` | `%c` | 1 byte |
| `int` | Integer, max about 2.1 billion | `get_int` | `%i` | 4 bytes |
| `long` | Bigger integer | `get_long` | `%li` | 8 bytes |
| `float` | Decimal number | `get_float` | `%f` | 4 bytes |
| `double` | More precise decimal | `get_double` | `%f` | 8 bytes |
| `string` | A run of text `"Chan"` | `get_string` | `%s` | |

**5. `printf` fills values into placeholders in order.**

```c
printf("%s is %i years old\n", name, age);
```

The first placeholder `%s` pairs with the first value `name`, the second `%i` with `age`. Both the count and the order have to match.

## 💻 Code

```c
#include <cs50.h>   // get_string, get_int, the string type
#include <stdio.h>  // printf

int main(void)
{
    string name = get_string("What's your pet's name? ");
    int age = get_int("How old is it? ");

    printf("%s is %i years old\n", name, age);
}
```

```
$ ./02-input-output
What's your pet's name? Cora
How old is it? 3
Cora is 3 years old
```

## 🐛 Easy pitfalls

| Symptom | Cause | Fix |
| --- | --- | --- |
| Compiler doesn't recognize `string` or `get_string` | Forgot `#include <cs50.h>` | Add it at the top of the file |
| `error: format specifies type 'int' but the argument has type ...` | Placeholder and value type don't match, e.g. `%i` paired with a `string` | Check the table above; type and placeholder must match |
| A computed number turns into a weird negative | The result went over `int`'s limit (about 2.1 billion) | Switch to `long` and `%li` |

## 🔌 How it's used in embedded

- The chip has no keyboard and no `cs50.h`. What you `#include` becomes the chip vendor's libraries, e.g. ESP-IDF's `driver/gpio.h`, used the same way: include the header, then call the functions.
- Type sizes **depend on the chip**: `long` is 8 bytes on cs50.dev but only 4 bytes on the ESP32. That's why embedded code often uses the fixed-width types from `stdint.h`, such as `uint8_t` and `int32_t`.

## ✅ Self-check

<details>
<summary>❓ What does the line <code>string answer = get_string("name? ");</code> actually do?</summary>

1. Calls `get_string`, passing the prompt `"name? "` in as the argument
2. The function prints the prompt, waits for the user to type, then hands the typed text back as the return value
3. Declares a variable `answer` of type `string`
4. `=` puts the return value into `answer`

</details>

<details>
<summary>❓ What goes in a header file (.h)? Why #include it?</summary>

It holds function **declarations** (return type, function name, parameters), plus type definitions and constants, but **not** the actual implementations. After `#include`, the compiler knows the function exists and how to call it; the real code is only added in the linking stage of compilation.

</details>

---

<p align="center"><sub><a href="../README.en.md">↩ Back to 📘 01 · C Basics</a></sub></p>
