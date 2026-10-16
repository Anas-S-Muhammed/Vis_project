"""Calibration: temperature scaling."""

import numpy as np


class TemperatureScaler:
    def __init__(self):
        self.T = 1.0

    def fit(self, logits, labels):
        from scipy.optimize import minimize_scalar

        logits = np.asarray(logits, float)
        labels = np.asarray(labels, float)

        def nll(T):
            T = max(T, 1e-3)
            p = 1 / (1 + np.exp(-logits / T))
            p = np.clip(p, 1e-9, 1 - 1e-9)
            return -np.mean(labels * np.log(p) + (1 - labels) * np.log(1 - p))

        res = minimize_scalar(nll, bounds=(0.1, 10.0), method="bounded")
        self.T = float(res.x)
        return self

    def transform(self, logits):
        return 1 / (1 + np.exp(-np.asarray(logits, float) / self.T))
