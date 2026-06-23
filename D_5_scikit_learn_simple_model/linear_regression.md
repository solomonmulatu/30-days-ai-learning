# Linear Regression for Beginners

## What is Linear Regression?

Linear Regression is one of the simplest Machine Learning algorithms.

It helps us learn the relationship between:
- an **input** (`x`)
- and an **output** (`y`)

### Examples
- Items sold → Revenue
- Hours studied → Exam score
- House size → House price

The model tries to find the best straight line that fits the data.

---

## The Formula

Linear Regression uses this formula:

```text
y = mx + b
```

Where:
- `y` = predicted output
- `x` = input value
- `m` = slope
- `b` = intercept

---

## Understanding the Slope (m)

The slope tells us:

> How much `y` changes when `x` increases by 1.

### Example

```text
y = 100x
```

This means:
- every extra item sold increases revenue by 100 ETB.

---

## Understanding the Intercept (b)

The intercept is the value of `y` when `x = 0`.

### Example

```text
y = 100x + 50
```

This means:
- even if we sell 0 items,
- revenue starts at 50.

---

## Example Dataset

| Items Sold (X) | Revenue (y) |
|---|---|
| 1 | 100 |
| 5 | 500 |
| 10 | 1000 |
| 20 | 2000 |
| 50 | 5000 |

The pattern is:

```text
y = 100x
```

---