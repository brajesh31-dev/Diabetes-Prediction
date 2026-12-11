"""Synthetic binary classification fixture. Not a simulation of diabetes."""
import numpy as np

FEATURES = ("signal_a", "signal_b", "signal_c", "noise_a", "noise_b", "noise_c")
SEED = 31415
N_SAMPLES = 600


def fixture(seed=SEED, n=N_SAMPLES):
    """Return generated arrays; no disk access, health variables or original data."""
    if not isinstance(n, int) or not 100 <= n <= 10000:
        raise ValueError("fixture size must be an integer between 100 and 10000")
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(n, len(FEATURES)))
    # Artificial decision rule; labels are neither diagnoses nor prevalence.
    latent = 1.4 * x[:, 0] - x[:, 1] + 0.7 * x[:, 2] ** 2 + rng.normal(0, 1.2, n)
    y = (latent > 0.6).astype(np.int64)
    missing = rng.random(x.shape) < 0.07
    x[missing] = np.nan
    return x, y
