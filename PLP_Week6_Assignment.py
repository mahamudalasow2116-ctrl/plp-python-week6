# WEEK 6 PYTHON ASSIGNMENT
## Safe Functions and Error Handling

**Name:** Mahamud Abdi  
**Subject:** Python Programming  
**GitHub Repository:** `plp-python-week6`

---

## QUESTION 1: SAFE FUNCTIONS

**Filename: `safe_tools.py`**

```python
# Function 1: Safe Division
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"


# Function 2: Safe Number Conversion
def safe_number(text):
    try:
        return int(text)
    except ValueError:
        return "Not a number"


# Function 3: Safe Dictionary Lookup
def get_field(learner, key):
    try:
        return learner[key]
    except KeyError:
        return "Field not found"


# Test the functions

print(safe_divide(10, 2))
print(safe_divide(10, 0))

print(safe_number("42"))
print(safe_number("abc"))

learner = {"name": "Amina", "score": 82}

print(get_field(learner, "score"))
print(get_field(learner, "email"))
```

---

## EXPECTED OUTPUT

```text
5.0
Cannot divide by zero
42
Not a number
82
Field not found
```

---

## README.md

**Assignment Title:** Week 6 Python Assignment – Safe Functions and Error Handling

**Files:**

- `safe_tools.py` – Contains three safe functions for division, number conversion, and dictionary lookup.
- `README.md` – Provides the assignment description and explains the use of error handling.

**Question: Why can the if check not catch abc on its own?**

An `if` statement can check conditions, but it cannot automatically catch errors that occur when converting invalid text into an integer. The `try` and `except ValueError` blocks catch the conversion error and prevent the program from crashing.

---

## CONCLUSION

This assignment demonstrates how to:

1. Use `try` and `except` to handle errors.
2. Catch specific errors such as `ZeroDivisionError`, `ValueError`, and `KeyError`.
3. Prevent programs from crashing when users provide invalid input.
4. Write safe and reliable Python functions.

**GitHub Repository:** `plp-python-week6`  
**Visibility:** Public
