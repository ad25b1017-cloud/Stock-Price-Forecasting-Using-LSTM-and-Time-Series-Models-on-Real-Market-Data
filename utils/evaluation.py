import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error

def regression_metrics(actual, predicted):
    actual = np.asarray(actual, dtype=float).reshape(-1)
    predicted = np.asarray(predicted, dtype=float).reshape(-1)
    n = min(len(actual), len(predicted))
    actual, predicted = actual[:n], predicted[:n]
    if n == 0:
        raise ValueError("No observations to evaluate.")
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(mean_squared_error(actual, predicted))
    valid = np.abs(actual) > 1e-8
    mape = float(np.mean(np.abs((actual[valid] - predicted[valid]) / actual[valid])) * 100) if valid.any() else float("nan")
    if n > 1:
        actual_dir = np.sign(np.diff(actual))
        pred_dir = np.sign(predicted[1:] - actual[:-1])
        directional = float(np.mean(actual_dir == pred_dir) * 100)
    else:
        directional = float("nan")
    return {"MAE": mae, "RMSE": rmse, "MAPE (%)": mape, "Directional Accuracy (%)": directional}
