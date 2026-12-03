from sklearn.datasets import load_iris

d = load_iris(as_frame=True)
f = d.frame.rename(columns={
    "sepal length (cm)": "panjang_sepal",
    "sepal width (cm)": "lebar_sepal",
    "petal length (cm)": "panjang_petal",
    "petal width (cm)": "lebar_petal",
})
f["spesies"] = d.target_names[f.pop("target")]
f.to_csv("iris.csv", index=False)