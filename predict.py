import joblib 
model=joblib.load("models/model.pkl")
hours=int(input("enter study hours:"))
if hours>10:
    hours=10
else:
    pass
prediction=model.predict([[hours]])
print("predict score is=",prediction)
