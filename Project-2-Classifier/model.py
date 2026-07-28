import re
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    precision_score,
    recall_score,
    f1_score,
)

IRIS_URL = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
LAPTOP_URL = "https://raw.githubusercontent.com/37Degrees/DataSets/master/laptops.csv"


def load_iris():
    try:
        df = pd.read_csv(IRIS_URL)
    except Exception:
        from sklearn.datasets import load_iris as sklearn_iris
        raw = sklearn_iris()
        df = pd.DataFrame(raw.data, columns=["sepal_length", "sepal_width", "petal_length", "petal_width"])
        df["species"] = [raw.target_names[i] for i in raw.target]

    features = ["sepal_length", "sepal_width", "petal_length", "petal_width"]
    target = "species"
    colors = {
        "setosa": "#4361EE",
        "versicolor": "#3A0CA3",
        "virginica": "#F72585",
    }
    return df, features, target, colors


def parse_storage(val):
    total = 0
    for num, unit in re.findall(r"(\d+)\s*(GB|TB)", str(val)):
        total += int(num) * (1000 if unit == "TB" else 1)
    return total if total > 0 else None


def load_laptops():
    df = pd.read_csv(LAPTOP_URL, encoding="latin-1")
    df = df.rename(columns={" Storage": "Storage", "Price (Euros)": "Price_Euros"})

    top5 = ["Dell", "Lenovo", "HP", "Asus", "Acer"]
    df = df[df["Manufacturer"].isin(top5)].copy()

    df["RAM_GB"] = df["RAM"].str.extract(r"(\d+)").astype(float)
    df["Weight_kg"] = df["Weight"].str.extract(r"([\d.]+)").astype(float)
    df["Screen_in"] = df["Screen Size"].str.extract(r"([\d.]+)").astype(float)
    df["CPU_GHz"] = df["CPU"].str.extract(r"(\d+\.?\d*)GHz").astype(float)
    df["Storage_GB"] = df["Storage"].apply(parse_storage)
    df["Price_Euros"] = df["Price_Euros"].str.replace(",", ".", regex=False).astype(float)

    features = ["RAM_GB", "Weight_kg", "Screen_in", "CPU_GHz", "Storage_GB", "Price_Euros"]
    df = df.dropna(subset=features)

    target = "Manufacturer"
    colors = {
        "Dell": "#4361EE",
        "Lenovo": "#3A0CA3",
        "HP": "#F72585",
        "Asus": "#7209B7",
        "Acer": "#4CC9F0",
    }
    return df, features, target, colors


def prepare_data(df, features, target, testsize=0.2, scale=True):
    X = df[features]
    y = df[target]

    Xtrain, Xtest, ytrain, ytest = train_test_split(
        X, y, test_size=testsize, random_state=42, shuffle=True
    )

    if scale:
        scaler = StandardScaler()
        Xtrain = scaler.fit_transform(Xtrain)
        Xtest = scaler.transform(Xtest)
    else:
        scaler = None
        Xtrain = Xtrain.values
        Xtest = Xtest.values

    return Xtrain, Xtest, ytrain, ytest, scaler


def train_model(Xtrain, ytrain, k=5):
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(Xtrain, ytrain)
    return model


def evaluate_model(model, Xtest, ytest):
    ypred = model.predict(Xtest)
    labels = sorted(ytest.unique())
    return {
        "ypred": ypred,
        "accuracy": accuracy_score(ytest, ypred),
        "cm": confusion_matrix(ytest, ypred, labels=labels),
        "labels": labels,
        "precision": precision_score(ytest, ypred, average="weighted", zero_division=0),
        "recall": recall_score(ytest, ypred, average="weighted", zero_division=0),
        "f1": f1_score(ytest, ypred, average="weighted", zero_division=0),
    }


def elbow_data(Xtrain, ytrain, Xtest, ytest, krange=range(1, 31)):
    errors = []
    for k in krange:
        m = KNeighborsClassifier(n_neighbors=k)
        m.fit(Xtrain, ytrain)
        errors.append(1 - accuracy_score(ytest, m.predict(Xtest)))
    return list(krange), errors


def predict_one(model, scaler, features, values):
    row = pd.DataFrame([values], columns=features)
    if scaler is not None:
        row = scaler.transform(row)
    else:
        row = row.values
    pred = model.predict(row)[0]
    proba = None
    if hasattr(model, "predict_proba"):
        proba = dict(zip(model.classes_, model.predict_proba(row)[0]))
    return pred, proba
