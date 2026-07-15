import pandas as pd 
from sklearn.linear_model import LinearRegression 
import joblib 
data=pd.read_csv("data/student_scores.csv")
X=data[["Hours"]]
y=data["Score"]
model=LinearRegression()
model.fit(X,y)
joblib.dump(model,"models/model.pkl")
print("model train sucessfully")
print("model saved in models")
