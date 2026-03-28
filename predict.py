import numpy as np
from tensorflow.keras.models import load_model

# 1. Load the pre-trained model from the 'model' folder
model = load_model("model/student_model.keras")

print("--- Student Grade Prediction System ---")
print("Please enter the following student details to predict the score:")

# 2. Get user input based on your CSV headers
# We use float() to allow decimal inputs
hours = float(input("Study Hours: "))
practice = float(input("Practice Hours: "))
team_work = float(input("TeamWork Hours: "))
midterm = float(input("MidTerm Score: "))
final_exam = float(input("FinalExam Score: "))

# 3. Prepare input data for the model
# The order MUST match: Hours, Practice, TeamWork, MidTerm, FinalExam
input_data = np.array([[hours, practice, team_work, midterm, final_exam]])

# 4. Perform the prediction
prediction = model.predict(input_data)

# 5. Display the result
print("-" * 40)
# Showing the score with 2 decimal places
print(f"Predicted Student Score: {prediction[0][0]:.2f}")
print("-" * 40)