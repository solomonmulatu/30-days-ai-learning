import numpy as np
from  sklearn.tree import DecisionTreeClassifier


X=np.array([
    [21,51],
    [11,51],
    [35,45],
    [19,49],
])

Y=np.array([1,0,0,0])
clf = DecisionTreeClassifier()

clf.fit(X, Y)

input=np.array([[20,49]])

prediction=clf.predict(input)

status="pass" if prediction[0]==1 else "fail"
print(status)