import sklearn as skl
from sklearn import tree

Var1 = [[170, 180, 12], [160, 200, 10], [150, 150, 7], [140, 120, 5], [200, 300, 16], [120, 180, 5], [130, 160, 6], [180, 220, 14], [190, 250, 15], [110, 140, 4]]
Var2 = ["male", "male", "female", "female", "male", "male", "female", "female", "male", "female"]

clf = tree.DecisionTreeClassifier()
clf = clf.fit(Var1, Var2)

prediction = clf.predict([[120, 135, 5]])
print(prediction)