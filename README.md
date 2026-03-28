# Student Grade Prediction System 🎓

A Deep Learning project built with **TensorFlow** and **Keras** to predict a student's final academic performance score based on study habits and exam results.

## 📌 Project Overview
The model analyzes various factors to estimate a final success score (0-100). This is a **regression** problem where the neural network learns the relationship between academic efforts and final outcomes.

## 📊 Features (Inputs)
The model takes 5 input parameters:
1. **Study Hours:** Average daily study time.
2. **Practice Hours:** Time spent on practical exercises.
3. **TeamWork:** Involvement in group activities (0 or 1).
4. **MidTerm Score:** Midterm exam result (0-100).
5. **FinalExam Score:** Final exam result (0-100).

## 🛠️ Installation
1. Clone the repository:
   ```bash
   git clone [https://github.com/SergucKirgiz/Student-Grade-Prediction.git](https://github.com/SergucKirgiz/Student-Grade-Prediction.git)
Install the required libraries:

Bash
pip install -r requirements.txt
🚀 Usage
Train the Model:

Bash
python train.py
Predict a Grade:

Bash
python predict.py
🧠 Model Structure
Architecture: Dense Neural Network (Sequential)

Loss Function: Mean Squared Error (MSE)

Optimizer: Adam

Epochs: 128