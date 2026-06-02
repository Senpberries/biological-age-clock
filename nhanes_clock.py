import pandas as pd 
import pyreadstat 

demo, _ = pyreadstat.read_xport("/Users/senyang/Desktop/DEMO_J.XPT") 
chol, _ = pyreadstat.read_xport("/Users/senyang/Desktop/TCHOL_J.XPT")
glucose, _ = pyreadstat.read_xport("/Users/senyang/Desktop/GLU_J.XPT")
biopro, _ = pyreadstat.read_xport("/Users/senyang/Desktop/BIOPRO_J.XPT")


df = demo.merge(chol, on="SEQN", how="inner")
df = df.merge(glucose, on="SEQN", how="inner")
df = df.merge(biopro, on="SEQN", how="inner")

print(df.shape)
print(df[["RIDAGEYR", "LBXTC", "LBXGLU", "LBXSAL", "LBXSCR"]])

from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split

features = ["LBXTC", "LBXGLU", "LBXSAL", "LBXSCR", "LBXSCA", "LBXSTP", "LBXSBU", "LBXSUA", "LBXSCH", "LBXSTR", "LBXSIR"]
target = "RIDAGEYR"

df_clean = df[features + [target]].dropna()

X = df_clean[features]
y = df_clean[target]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

model = RandomForestRegressor(n_estimators=100)
model.fit(X_train, y_train)

print(f"Model accuracy: {model.score(X_test, y_test)}")

importances = pd.Series(model.feature_importances_, index=features)
print(importances.sort_values(ascending=False))

import matplotlib.pyplot as plt


df_test = X_test.copy()
df_test["biological_age"] = model.predict(X_test)
df_test["actual_age"] = y_test.values
df_test["age_gap"] = df_test["biological_age"] - df_test["actual_age"]

print(df_test[["actual_age", "biological_age", "age_gap"]].head(10))
print(f"\nAverage age gap: {df_test['age_gap'].mean():.2f}")
print(f"People aging faster than average: {(df_test['age_gap'] > 0).sum()}")
print(f"People aging slower than average: {(df_test['age_gap'] < 0).sum()}")

plt.scatter(df_clean["LBXGLU"], df_clean["RIDAGEYR"], alpha=0.3)
plt.xlabel("Fasting Glucose (mg/dL)")
plt.ylabel("Age (years)")
plt.title("Glucose vs Age - NHANES 2017-2018")
plt.show()