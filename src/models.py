from sklearn.ensemble import IsolationForest
from sklearn.covariance import EllipticEnvelope
import pandas as pd

def detect_anomalies_iforest(data, contamination=0.01):
    """
    Detects anomalies using Isolation Forest.
    """
    model = IsolationForest(contamination=contamination, random_state=42)
    model.fit(data)
    anomalies = model.predict(data)
    return anomalies # -1 for anomaly, 1 for normal

def detect_anomalies_ee(data, contamination=0.01):
    """
    Detects anomalies using Elliptic Envelope.
    """
    model = EllipticEnvelope(contamination=contamination, random_state=42)
    model.fit(data)
    anomalies = model.predict(data)
    return anomalies # -1 for anomaly, 1 for normal
