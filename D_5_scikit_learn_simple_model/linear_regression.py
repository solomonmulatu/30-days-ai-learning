import numpy as np
from sklearn.linear_model import LinearRegression

# ---------------------------------------------------
# STEP 1: Prepare the Training Data
# ---------------------------------------------------

# X = Input data
# In this example:
# X represents the number of items sold.
#
# IMPORTANT:
# sklearn expects X to be a 2D array:
# [[1], [5], [10]]
# instead of:
# [1, 5, 10]
X = np.array([[1], [5], [10], [20], [50]])

# y = Output / Target values
# This represents the revenue earned for each input.
#
# Example:
# Selling 1 item  -> 100 ETB
# Selling 5 items -> 500 ETB
y = np.array([100, 500, 1000, 2000, 5000])


# ---------------------------------------------------
# STEP 2: Create the Linear Regression Model
# ---------------------------------------------------

# Here we create an empty AI/ML model.
# At this point the model knows nothing yet.
model = LinearRegression()


# ---------------------------------------------------
# STEP 3: Train the Model
# ---------------------------------------------------

# The fit() function teaches the model using our data.
#
# During training the model tries to learn:
#
# y = mx + b
#
# Where:
# m = slope (how much y changes when x increases)
# b = intercept (starting value when x = 0)
#
# The model automatically calculates the best values.
model.fit(X, y)


# ---------------------------------------------------
# STEP 4: Make a Prediction
# ---------------------------------------------------

# New input data:
# What if we sell 100 items?
new_input = np.array([[100]])

# predict() uses the learned pattern to estimate revenue.
prediction = model.predict(new_input)

# prediction[0] gets the first value from the returned array.
print(f"Predicted Revenue for 100 items: {prediction[0]:.2f} ETB")


# ---------------------------------------------------
# STEP 5: Check Model Accuracy
# ---------------------------------------------------

# model.score() returns the R² score.
#
# R² score range:
# 1.0 = perfect prediction
# 0.0 = very poor prediction
#
# Since our data follows a perfect straight line,
# the score becomes 1.0
print(f"Model Score: {model.score(X, y)}")


# ---------------------------------------------------
# STEP 6: View the Slope (m)
# ---------------------------------------------------

# coef_ stores the slope value.
#
# In our example:
# slope ≈ 100
#
# Meaning:
# every additional item sold increases revenue by 100 ETB
print("Slope (m):", model.coef_[0])


# ---------------------------------------------------
# STEP 7: View the Intercept (b)
# ---------------------------------------------------

# intercept_ stores the b value in:
#
# y = mx + b
#
# In this example the intercept is almost 0,
# meaning revenue starts near 0 when no items are sold.
#
# round(..., 2) makes the output cleaner.
print("Intercept (b):", round(model.intercept_, 2))