# Decision Trees for Beginners

## What is a Decision Tree?

A Decision Tree is a Machine Learning algorithm that makes decisions using rules.

It works similarly to how humans make decisions.

Example:

```text
IF stock is low
AND sales are high
THEN restock soon
```

The model learns these rules automatically from data.

---

## Real-World Example

Imagine you manage a store.

You want to know:

> Which products should be restocked soon?

The model can learn from:
- current stock
- sales speed

and then predict:
- High Priority
- Low Priority

---

## Understanding the Dataset

### Input Features (X)

Each row contains:

```text
[Current Stock, Daily Sales Velocity]
```

Example:

```text
[5, 12]
```

means:
- 5 items left in stock
- 12 items sold per day

---

## Training Data Example

| Current Stock | Daily Sales | Priority |
|---|---|---|
| 5 | 12 | High |
| 50 | 2 | Low |
| 2 | 15 | High |
| 100 | 1 | Low |
| 10 | 8 | High |

---

## Labels (y)

The labels are the correct answers.

```python
0 = Low Priority
1 = High Priority
```

Example:

```python
y = [1, 0, 1, 0, 1]
```

This tells the model:
- which products need urgent restocking
- and which products do not

---

## Python Example

```python
import numpy as np
from sklearn.tree import DecisionTreeClassifier

# Training data
X = np.array([
    [5, 12],
    [50, 2],
    [2, 15],
    [100, 1],
    [10, 8]
])

# Labels
y = np.array([1, 0, 1, 0, 1])

# Create the model
clf = DecisionTreeClassifier()

# Train the model
clf.fit(X, y)

# Predict a new item
new_item = np.array([[8, 10]])

prediction = clf.predict(new_item)

print(prediction)
```

---

## What Happens During Training?

When we call:

```python
clf.fit(X, y)
```

the model:
1. studies the data
2. finds patterns
3. creates decision rules

Example learned rule:

```text
IF stock < 10
AND daily sales > 5
THEN High Priority
```

---

## How Prediction Works

After training, we can give the model new data.

Example:

```python
new_item = [[8, 10]]
```

Meaning:
- 8 items left
- sells 10 per day

The model analyzes this and predicts:

```text
High Priority
```

---

## Why It Is Called a "Tree"

The model creates branching decisions like this:

```text
            Is stock < 10?
                 |
         -----------------
         |               |
       YES              NO
         |               |
   Are sales > 5?     Low Priority
         |
     ----------
     |        |
    YES      NO
     |        |
 High      Low
Priority  Priority
```

This structure looks like a tree.

---

## Classification vs Regression

Decision Trees are often used for:

### Classification
Predict categories:
- Spam or Not Spam
- Fraud or Safe
- High Priority or Low Priority

### Regression
Predict numbers:
- House price
- Revenue
- Temperature

---

## Advantages of Decision Trees

- Easy to understand
- Works like human reasoning
- Handles both numbers and categories
- Good for beginner ML projects

---

## Disadvantages

- Can overfit data
- May become too complex
- Sometimes less accurate than advanced models

---

## Key Concepts Summary

- Decision Trees learn decision rules from data.
- They work using IF/ELSE style logic.
- `fit()` trains the model.
- `predict()` makes predictions.
- Classification predicts categories.

---

