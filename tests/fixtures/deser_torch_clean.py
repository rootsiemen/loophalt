import torch
import joblib
import numpy as np

model = torch.load("model.pt")
clf = joblib.load("clf.pkl")
arr = np.load("data.npy", allow_pickle=False)
arr2 = np.load("data.npy")
script = torch.jit.load("model.pt")
