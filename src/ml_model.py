import pandas as pd
import numpy as np
import ast
from sklearn.ensemble import RandomForestRegressor
import joblib

from scheduler import fcfs, sstf, scan, cscan


def extract_features(requests, head):
    return [
        len(requests),
        np.mean(requests),
        np.std(requests),
        max(requests),
        min(requests),
        head
    ]


def train_model():
    df = pd.read_csv("../data/disk_requests.csv")

    X = []
    y = []

    for _, row in df.iterrows():
        requests = ast.literal_eval(row["request_sequence"])
        head = row["head"]

        features = extract_features(requests, head)

        times = [
            fcfs(requests, head),
            sstf(requests, head),
            scan(requests, head),
            cscan(requests, head)
        ]

        best = min(times)
        X.append(features)
        y.append(best)

    model = RandomForestRegressor()
    model.fit(X, y)

    joblib.dump(model, "../models/model.pkl")
    print("Model trained & saved!")


def predict_seek_time(requests, head):
    model = joblib.load("../models/model.pkl")
    features = np.array(extract_features(requests, head)).reshape(1, -1)
    return model.predict(features)[0]