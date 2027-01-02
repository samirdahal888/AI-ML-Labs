# Step 1: train the model once and save it to a file
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split

df = pd.read_csv("titanic.csv")

# Clean the data
df["Age"] = df["Age"].fillna(df["Age"].median())       # fill missing ages
df["Sex"] = df["Sex"].map({"male": 0, "female": 1})    # text to number

X = df[["Pclass", "Sex", "Age"]]
y = df["Survived"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

model = LogisticRegression()
model.fit(X_train, y_train)
print(f"Accuracy: {model.score(X_test, y_test):.0%}")

joblib.dump(model, "model.joblib")
print("Saved model.joblib")
