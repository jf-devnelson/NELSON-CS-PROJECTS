
# ==========================================================
# PRACTICAL 2: MULTIVARIATE LINEAR REGRESSION
# PREDICT STUDENT PERFORMANCE
# ==========================================================


# TASK 1 & 2: IMPORT REQUIRED LIBRARIES

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error


# ==========================================================
# TASK 3: DATA PREPARATION
# ==========================================================

# Step 1: Create the dataset using Python dictionary

data = {
    'Hours': [1, 2, 3, 4.5, 5, 6, 7, 8, 9, 10],

    'Practice_Exams': [0, 1, 1, 2, 2, 2, 3, 3, 3, 4],

    'Scores': [20, 30, 50, 52, 60, 62, 70, 78, 85, 95]
}


# Step 2: Convert dictionary into Pandas DataFrame

df = pd.DataFrame(data)


# Step 3: Display the complete DataFrame

print("\nSTUDENT PERFORMANCE DATASET")

print(df)


# ==========================================================
# DATA VISUALIZATION
# ==========================================================

# Step 4: Create a scatter plot of Hours vs Scores

plt.scatter(df['Hours'], df['Scores'], color='blue')


# Step 5: Add title and axis labels

plt.title('Study Hours vs Student Exam Scores')

plt.xlabel('Study Hours')

plt.ylabel('Exam Scores')


# Step 6: Display the graph

plt.grid(True)

plt.show()


# ==========================================================
# MULTIVARIATE LINEAR REGRESSION AND MODEL TRAINING
# ==========================================================

# Step 7: Select independent variables (features)

X = df[['Hours', 'Practice_Exams']]


# Step 8: Select dependent variable (target)

y = df['Scores']


# Step 9: Split data into training and testing sets

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)


# Display training and testing sizes

print("\nTRAINING AND TESTING DATA")

print("Training samples:", len(X_train))

print("Testing samples:", len(X_test))


# Step 10: Create a Multivariate Linear Regression model

model = LinearRegression()


# Step 11: Train the model using both features

model.fit(X_train, y_train)


print("\nMODEL TRAINED SUCCESSFULLY")


# Display model coefficients

print("Intercept:", model.intercept_)

print("Hours coefficient:", model.coef_[0])

print("Practice Exams coefficient:", model.coef_[1])


# ==========================================================
# IMPLEMENT PREDICTIONS
# ==========================================================

# Step 12: Create new student data

new_student = pd.DataFrame({
    'Hours': [6.5],
    'Practice_Exams': [3]
})


# Step 13: Predict the student's examination score

predicted_score = model.predict(new_student)


# Step 14: Display prediction with clear formatting

print("\nNEW STUDENT PERFORMANCE PREDICTION")

print("Study Hours: 6.5")

print("Practice Exams Completed: 3")

print(f"Predicted Exam Score: {predicted_score[0]:.2f}")


# ==========================================================
# MODEL EVALUATION
# ==========================================================

# Step 15: Predict scores using the testing dataset

y_pred = model.predict(X_test)


# Step 16: Create a comparison table

comparison = pd.DataFrame({
    'Actual Score': y_test.values,
    'Predicted Score': y_pred
})


# Step 17: Display actual versus predicted scores

print("\nACTUAL VS PREDICTED SCORES")

print(comparison.round(2))


# Step 18: Calculate Mean Absolute Error (MAE)

mae = mean_absolute_error(y_test, y_pred)


# Step 19: Calculate Mean Squared Error (MSE)

mse = mean_squared_error(y_test, y_pred)


# Step 20: Display evaluation results

print("\nMODEL EVALUATION RESULTS")

print(f"Mean Absolute Error (MAE): {mae:.2f}")

print(f"Mean Squared Error (MSE): {mse:.2f}")


# ==========================================================
# END OF PRACTICAL
# ==========================================================

print("\nPRACTICAL 2 COMPLETED SUCCESSFULLY")
