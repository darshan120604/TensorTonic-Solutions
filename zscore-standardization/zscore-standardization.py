import numpy as np


def zscore_standardize(
    X: list, axis: int = 0, eps: float = 1e-12
) -> np.ndarray:
  """
    Returns population Z-scores as a NumPy array matching the shape of X.
    """
  # Convert input list to a floating-point NumPy array
  a = np.asarray(X, dtype=float)

  # Compute mean and population std (ddof=0 by default) along the given axis
  mean = np.mean(a, axis=axis, keepdims=True)
  std = np.std(a, axis=axis, keepdims=True)

  # Replace small standard deviations with 1.0 to avoid division by zero
  safe_std = np.where(std > eps, std, 1.0)

  # Compute Z-scores and zero out slices where std <= eps
  z = np.where(std > eps, (a - mean) / safe_std, 0.0)

  return z
