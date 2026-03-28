import pandas as pd
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

data = pd.read_csv("data/Student_Grades.csv")
print(data.head())

y = data["Scores"]
x = data.drop(columns=["Scores","Grade"])

y=y.values.astype("float32")
x=x.values.astype("float32")

model = Sequential()
model.add(Dense(16))
model.add(Dense(32,activation="relu"))
model.add(Dense(32,activation="relu"))
model.add(Dense(1))

model.compile(optimizer="adam",loss="mse")
model.fit(x,y,epochs=128,batch_size=16)

model.save("model/student_model.keras")
print("Saved model")

