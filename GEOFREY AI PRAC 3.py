
# ============================================================
# TVET CDACC - COMPUTER SCIENCE LEVEL 6
# PRACTICAL 2
# PREDICT STUDENT PERFORMANCE USING
# MULTIVARIATE LINEAR REGRESSION
# ============================================================


# ============================================================
# TASK 1: SET UP PYTHON ENVIRONMENT
# ============================================================

# Install Python and configure it in VS Code.
# Install the required libraries using the terminal:
# pip install pandas numpy matplotlib scikit-learn


# ============================================================
# TASK 2: IMPLEMENT LIBRARIES
# ============================================================

# Import Pandas for data manipulation

import pandas as pd

# Import NumPy for numerical operations

import numpy as np

# Import Matplotlib for data visualization

import matplotlib.pyplot as plt

# Import train_test_split for splitting the dataset

from sklearn.model_selection import train_test_split

# Import Linear Regression algorithm

from sklearn.linear_model import LinearRegression

# Import evaluation metrics

from sklearn.metrics import mean_absolute_error, mean_squared_error


# ============================================================
# TASK 3: DATA PREPARATION
# ============================================================

# Step 1: Create the dataset manually using Python dictionary

data = {
    'Hours': [1, 2, 3, 4.5, 5, 6, 7, 8, 9, 10],

    'Practice_Exams': [0, 1, 1, 2, 2, 2, 3, 3, 3, 4],

    'Scores': [20, 30, 50, 52, 60, 62, 70, 78, 85, 95]
}


# Step 2: Convert the dictionary into a Pandas DataFrame

df = pd.DataFrame(data)


# Step 3: Display the complete DataFrame

print("\n======================================")
print("STUDENT PERFORMANCE DATASET")
print("======================================")

print(df.to_string(index=False))


# ============================================================
# DATA VISUALIZATION
# ============================================================

# Step 4: Create a scatter plot showing Hours against Scores

plt.scatter(df['Hours'], df['Scores'], color='blue', marker='o')

# Step 5: Add the graph title

plt.title('Student Study Hours vs Exam Scores')

# Add X-axis label

plt.xlabel('Study Hours')

# Add Y-axis label

plt.ylabel('Examination Scores')

# Add grid lines

plt.grid(True)

# Step 6: Display the scatter plot

plt.show()


# ============================================================
# MULTIVARIATE LINEAR REGRESSION
# ============================================================

# Step 7: Select independent variables (features)

# Both Hours and Practice_Exams will be used for prediction

X = df[['Hours', 'Practice_Exams']]


# Step 8: Select dependent variable (target)

# Scores is the variable we want to predict

y = df['Scores']


# Step 9: Split the dataset into training and testing sets

# 80% of the data is used for training
# 20% of the data is used for testing
# random_state ensures reproducible results

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Display the number of training and testing records

print("\n======================================")
print("TRAINING AND TESTING DATA")
print("======================================")

print("Training records:", len(X_train))
print("Testing records:", len(X_test))


# Step 10: Create the Linear Regression model

model = LinearRegression()


# Step 11: Train the model using training data

model.fit(X_train, y_train)


print("\n======================================")
print("MODEL TRAINING")
print("======================================")

print("Multivariate Linear Regression model trained successfully.")


# Display the model coefficients

print("Intercept:", round(model.intercept_, 2))

print("Hours Coefficient:", round(model.coef_[0], 2))

print("Practice Exams Coefficient:", round(model.coef_[1], 2))


# ============================================================
# IMPLEMENT PREDICTIONS
# ============================================================

# Step 12: Create data for a new student

# The student studies for 6.5 hours
# The student has completed 3 practice exams

new_student = pd.DataFrame({
    'Hours': [6.5],
    'Practice_Exams': [3]
})


# Step 13: Use the trained model to predict the score

predicted_score = model.predict(new_student)


# Step 14: Display the prediction clearly

print("\n======================================")
print("NEW STUDENT SCORE PREDICTION")
print("======================================")

print("Study Hours: 6.5 hours")

print("Practice Exams Completed: 3")

print(f"Predicted Examination Score: {predicted_score[0]:.2f}")


# ============================================================
# MODEL EVALUATION
# ============================================================

# Step 15: Predict scores using the testing dataset

y_pred = model.predict(X_test)


# Step 16: Create a comparison DataFrame

comparison = pd.DataFrame({
    'Actual Score': y_test.values,
    'Predicted Score': y_pred
})


# Step 17: Display actual versus predicted scores

print("\n======================================")
print("ACTUAL VS PREDICTED SCORES")
print("======================================")

print(comparison.round(2).to_string(index=False))


# Step 18: Calculate Mean Absolute Error (MAE)

mae = mean_absolute_error(y_test, y_pred)


# Step 19: Calculate Mean Squared Error (MSE)

mse = mean_squared_error(y_test, y_pred)


# Step 20: Display evaluation metrics

print("\n======================================")
print("MODEL EVALUATION RESULTS")
print("======================================")

print(f"Mean Absolute Error (MAE): {mae:.2f}")

print(f"Mean Squared Error (MSE): {mse:.2f}")


# ============================================================
# PRACTICAL COMPLETION
# ============================================================

print("\n======================================")
print("PRACTICAL 2 COMPLETED SUCCESSFULLY")
print("======================================")
