import numpy as np
from sklearn.tree import DecisionTreeClassifier

# ---------------------------------------------------
# STEP 1: Prepare the Training Data
# ---------------------------------------------------

# X = Input features
#
# Each row represents one product/item.
#
# The two values inside each row are:
# [Current Stock, Daily Sales Velocity]
#
# Current Stock:
# How many items are left in inventory.
#
# Daily Sales Velocity:
# How many items are sold per day.
#
# Example:
# [5, 12]
# means:
# - only 5 items left
# - sells 12 items per day
#
# This likely means the item needs restocking soon.
X = np.array([
    [5, 12],   # Low stock, high sales
    [50, 2],   # High stock, low sales
    [2, 15],   # Very low stock, very high sales
    [100, 1],  # Very high stock, very low sales
    [10, 8]    # Medium stock, medium-high sales
])


# ---------------------------------------------------
# STEP 2: Prepare the Labels (Answers)
# ---------------------------------------------------

# y = Correct answers for the training data
#
# Labels:
# 0 = Low Priority
# 1 = High Priority
#
# Meaning:
# Should this product be restocked soon?
#
# Example:
# [5, 12] -> 1
# because:
# - stock is low
# - sales are high
#
# So the model learns patterns from these examples.
y = np.array([1, 0, 1, 0, 1])


# ---------------------------------------------------
# STEP 3: Create the Decision Tree Model
# ---------------------------------------------------

# A Decision Tree learns by creating rules.
#
# Example of rules:
# IF stock is low AND sales are high
# THEN High Priority
#
# It works similarly to human decision-making.
clf = DecisionTreeClassifier()


# ---------------------------------------------------
# STEP 4: Train the Model
# ---------------------------------------------------

# fit() teaches the model using:
# - X = input data
# - y = correct answers
#
# The model studies patterns and creates decision rules.
clf.fit(X, y)


# ---------------------------------------------------
# STEP 5: Predict for a New Product
# ---------------------------------------------------

# New product information:
#
# [8, 10]
#
# Meaning:
# - 8 items left in stock
# - sells 10 items per day
#
# We want the model to decide:
# Should we restock soon?
new_item = np.array([[8, 10]])


# ---------------------------------------------------
# STEP 6: Make the Prediction
# ---------------------------------------------------

# predict() asks the trained model for an answer.
#
# The result will be:
# 0 or 1
prediction = clf.predict(new_item)


# ---------------------------------------------------
# STEP 7: Convert Numeric Output to Text
# ---------------------------------------------------

# If prediction is 1:
# -> "High Priority"
#
# Otherwise:
# -> "Low Priority"
status = "High Priority" if prediction[0] == 1 else "Low Priority" #ternary operator (a short way to write if/else in one line).


# ---------------------------------------------------
# STEP 8: Print Final Result
# ---------------------------------------------------

print(f"Prediction for new item: {status}")