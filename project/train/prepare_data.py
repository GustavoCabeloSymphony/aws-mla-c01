"""Prepare data for training"""
from pathlib import Path

from sklearn.datasets import load_iris

iris_bunch = load_iris(as_frame=True)
# Pylint: load_iris(as_frame=True) is a Bunch with .frame, but stubs infer tuple (false positive).
df = iris_bunch.frame.copy()  # pylint: disable=no-member

Path("data").mkdir(exist_ok=True)
df.to_csv("data/iris.csv", index=False)

print("Arquivo salvo em data/iris.csv")
print(df.head())
