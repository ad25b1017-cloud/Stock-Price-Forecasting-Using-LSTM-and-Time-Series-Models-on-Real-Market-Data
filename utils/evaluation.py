
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error


def regression_metrics(actual, predicted, previous_close=None):
    actual = np.asarray(actual, dtype=float).reshape(-1)
    predicted = np.asarray(predicted, dtype=float).reshape(-1)

    # Validate inputs
    if len(actual) == 0 or len(predicted) == 0:
        raise ValueError("No observations to evaluate.")

    if len(actual) != len(predicted):
        raise ValueError(
            f"Actual and predicted lengths do not match: "
            f"{len(actual)} actual vs {len(predicted)} predicted."
        )

    if not np.isfinite(actual).all() or not np.isfinite(predicted).all():
        raise ValueError("Actual and predicted values must be finite.")

    # Regression metrics
    mae = float(mean_absolute_error(actual, predicted))
    rmse = float(np.sqrt(mean_squared_error(actual, predicted)))

    valid = np.abs(actual) > 1e-8

    if valid.any():
        mape = float(
            np.mean(
                np.abs((actual[valid] - predicted[valid]) / actual[valid])
            ) * 100
        )
    else:
        mape = float("nan")

    # Directional accuracy
    if previous_close is not None:
        previous_close = float(previous_close)

        if not np.isfinite(previous_close):
            raise ValueError("previous_close must be a finite number.")

        actual_baseline = np.concatenate(
            ([previous_close], actual[:-1])
        )
        predicted_baseline = actual_baseline

        actual_direction = np.sign(actual - actual_baseline)
        predicted_direction = np.sign(predicted - predicted_baseline)

    elif len(actual) > 1:
        actual_direction = np.sign(np.diff(actual))
        predicted_direction = np.sign(predicted[1:] - actual[:-1])

    else:
        actual_direction = np.array([])
        predicted_direction = np.array([])

    if len(actual_direction) > 0:
        directional_accuracy = float(
            np.mean(actual_direction == predicted_direction) * 100
        )
    else:
        directional_accuracy = float("nan")

    return {
        "MAE": mae,
        "RMSE": rmse,
        "MAPE (%)": mape,
        "Directional Accuracy (%)": directional_accuracy
    }
