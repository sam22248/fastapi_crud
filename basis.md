# Python Full Course for Beginners — Complete Notes

**Course reference:** [Python Full Course for Beginners](https://www.youtube.com/watch?v=q3AuP01daL4)  
**Duration:** Approximately 2 hours

---

## Course overview

This beginner-friendly crash course is structured into six progressive parts. It is designed for learners with no prior coding experience and includes seven self-practice exercises and two hands-on mini projects.

### Course sections

- **Setup and installation:** Install and verify Python and Visual Studio Code (VS Code) on macOS or Windows, create a workspace folder, and run `.py` files from the terminal.
- **Part 1 — Fundamentals:** `print()`, case sensitivity, variables, primitive data types, `type()`, `input()`, string concatenation, and comments.
- **Part 2 — Type conversion and strings:** Implicit conversion, explicit type casting, string immutability, and common string operations.
- **Part 3 — Operators and conditionals:** Arithmetic, assignment, comparison, and logical operators; operator precedence; and `if`, `elif`, and `else`.
- **Mini Project 1 — Calculator:** Build a command-line calculator using user input, type casting, and conditional statements.
- **Part 4 — Loops and control flow:** `range()`, `while`, `for`, `break`, and `continue`.
- **Part 5 — Non-primitive data structures:** Lists, tuples, sets, and dictionaries.
- **Part 6 — Functions and modules:** Define reusable functions and import modules such as `math` and `random`.
- **Mini Project 2 — Guess the Number Game:** Build an interactive guessing game using `random`, a `while` loop, conditional hints, and `break`.

---

## 1. Setup and basics

### Running Python code

Create a file with a `.py` extension, such as `code.py`, and run it from the terminal:

```bash
python code.py
```

On macOS, you may need:

```bash
python3 code.py
```

### Case sensitivity

Python is case-sensitive. For example, `print()` works, while `Print()` raises an error.

### Printing output

Use `print()` to display output:

```python
print("Hello World")
print("Hello", "World")  # Prints the values on the same line, separated by a space
```

### Comments

Comments are ignored by the Python interpreter and are used to document code. A single-line comment begins with `#`.

```python
# This is a single-line comment
```

---

## 2. Variables and primitive data types

Variables are named memory containers used to store data. Use descriptive names. Variable names cannot start with a digit or use reserved keywords such as `True`, `False`, `if`, `for`, and `in`.

| Data type | Keyword | Description | Example |
|---|---|---|---|
| String | `str` | Text enclosed in single or double quotes | `name = "Tony Stark"` |
| Integer | `int` | Whole numbers | `age = 27` |
| Float | `float` | Decimal numbers | `cgpa = 9.6` |
| Boolean | `bool` | Logical values: `True` or `False` | `is_student = True` |

### Checking a data type

Use `type()` to check the type of a value:

```python
age = 27
print(type(age))  # <class 'int'>
```

### Getting user input

`input()` always captures data as a string (`str`).

```python
name = input("Enter your name: ")
```

---

## 3. Type conversion and type casting

1. **Type conversion (implicit):** Python automatically converts a value from one data type to another when appropriate. For example, `1 + 2.5` evaluates to `3.5` (a float).
2. **Type casting (explicit):** You manually convert a value using built-in functions such as `int()`, `float()`, `str()`, and `bool()`.

Example:

```python
age = int(input("Enter age: "))
print(age + 1)
```

---

## 4. Strings and string operations

Strings in Python are **immutable**. String operations return a new string rather than changing the original string.

String indexing is **zero-based**.

```python
name = "Tony Stark"

print(name.upper())                  # "TONY STARK"
print(name.lower())                  # "tony stark"
print(name.find("ark"))              # 7; returns -1 if not found
print(name.replace("Stark", "Man"))  # "Tony Man"
print("S" in name)                   # True; checks whether the substring exists
```

Common operations:

- `.upper()` — returns an uppercase version of the string.
- `.lower()` — returns a lowercase version of the string.
- `.find()` — returns the starting index of a substring, or `-1` if it is not found.
- `.replace()` — returns a string with matching text replaced.
- `in` — checks whether a substring is present.

---

## 5. Operators

### Arithmetic operators

| Operator | Meaning |
|---|---|
| `+` | Addition |
| `-` | Subtraction |
| `*` | Multiplication |
| `/` | Division |
| `//` | Floor division |
| `%` | Modulo / remainder |
| `**` | Exponentiation / power |

### Assignment shorthand operators

Examples include `+=`, `-=`, `*=`, `/=`, `%=`, and `**=`.

For example:

```python
x = 10
x += 5  # Equivalent to x = x + 5
```

### Operator precedence

The course presents the following order, from higher to lower precedence:

1. Parentheses: `()`
2. Power: `**`
3. Multiplication and division: `*`, `/`, `//`, `%`
4. Addition and subtraction: `+`, `-`

### Comparison operators

Comparison operators return a Boolean value (`True` or `False`).

- `==` — equal to
- `!=` — not equal to
- `>` — greater than
- `<` — less than
- `>=` — greater than or equal to
- `<=` — less than or equal to

### Logical operators

- `and` — `True` only when both conditions are `True`.
- `or` — `True` when at least one condition is `True`.
- `not` — reverses a Boolean value (`not True` becomes `False`).

---

## 6. Conditional statements (`if`, `elif`, `else`)

Python uses **indentation (four spaces)** rather than curly braces to define code blocks.

```python
marks = 88

if marks >= 80:
    print("Grade A")
elif marks >= 60:
    print("Grade B")
else:
    print("Grade C")
```

---

## 7. Loops and loop control

### `range(start, stop, step)`

`range()` generates a sequence of numbers up to, but not including, `stop`.

- `start` defaults to `0`.
- `step` defaults to `1`.

### `while` loop

A `while` loop runs as long as its condition remains `True`.

```python
i = 1

while i <= 5:
    print(i)
    i += 1
```

Make sure the loop condition can eventually become false; otherwise, the loop may run indefinitely.

### `for` loop

A `for` loop iterates over a sequence, such as a `range()` or a collection.

```python
for i in range(1, 6):
    print(i)
```

### Loop control keywords

- `break` — immediately exits the loop.
- `continue` — skips the remaining code in the current iteration and moves to the next iteration.

---

## 8. Non-primitive data structures

| Structure | Syntax | Mutable? | Ordered? | Key features and common methods |
|---|---|---:|---:|---|
| List | `[1, 2, 3]` | Yes | Yes | Allows duplicates and mixed types. Supports indexing, negative indexing, slicing (`list[start:end]`), `.append()`, `.insert(index, value)`, `.clear()`, and `len()`. |
| Tuple | `(1, 2, 3)` | No | Yes | An immutable sequence. Supports `.count(value)` and `.index(value)`. |
| Set | `{1, 2, 3}` | Yes | No | Stores unique elements and automatically removes duplicates. |
| Dictionary | `{"a": 1}` | Yes | Yes | Stores key-value pairs. Values are accessed and updated using keys, such as `dict["key"]`. |

### Lists

Lists are ordered and mutable collections. They support indexing, negative indexing, slicing, and methods such as `.append()`, `.insert()`, and `.clear()`.

### Tuples

Tuples are ordered and immutable sequences. Common methods include `.count()` and `.index()`.

### Sets

Sets are unordered collections that store only unique items.

### Dictionaries

Dictionaries are mutable collections of key-value pairs. Values are accessed and modified using their keys.

---

## 9. Functions and modules

### User-defined functions

Functions are reusable blocks of code created with `def`. They help avoid repeating code. Functions can accept parameters and arguments and return values using `return`.

```python
def calc_gst(price):
    return price + (price * 0.18)

final_price = calc_gst(100)  # 118.0
```

### Built-in functions

Examples covered in the course include:

- `print()`
- `input()`
- `type()`
- `len()`
- `min()`
- `max()`

### Modules

Modules are pre-built collections of functions that can be imported into a script.

Using the `math` module:

```python
import math

print(math.sqrt(16))  # 4.0
```

Using the `random` module:

```python
import random

print(random.randint(1, 50))  # Random integer between 1 and 50, inclusive
```

---

## 10. Mini projects

### Project 1: Simple calculator

This command-line calculator accepts two numbers and an operator. It supports addition, subtraction, multiplication, division, modulo, and exponentiation.

```python
a = float(input("Enter first number: "))
b = float(input("Enter second number: "))
op = input("Enter operator (+, -, *, /, %, **): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)
elif op == "%":
    print(a % b)
elif op == "**":
    print(a ** b)
else:
    print("Invalid operation")
```

### Project 2: Guess the Number Game

The game generates a random number between 1 and 50. The player keeps guessing until the correct number is entered. The game provides hints when the guess is too low or too high.

```python
import random

def play_game():
    lucky_number = random.randint(1, 50)

    while True:
        user_number = int(input("Guess the lucky number (1-50): "))

        if user_number == lucky_number:
            print("You won! Game over.")
            break
        elif user_number < lucky_number:
            print("Too low!")
        else:
            print("Too high!")

play_game()
```

---

## Course reference

- [Python Full Course for Beginners — Apna College](https://www.youtube.com/watch?v=q3AuP01daL4)
