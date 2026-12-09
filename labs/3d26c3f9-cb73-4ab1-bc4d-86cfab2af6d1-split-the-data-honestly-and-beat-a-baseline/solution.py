# --- cell 1 ---
import numpy as np


def split_and_baseline(X, y, train_frac, val_frac, test_frac, seed):
    rng = np.random.default_rng(seed)
    indices = rng.permutation(len(X))
    n = X.shape[0]
    n_train = round(n * train_frac)
    n_val = round(n * val_frac)
    n_test = round(n * test_frac)
    n_test = n - n_train - n_val
    train_idx = indices[:n_train]
    val_idx =  indices[n_train:n_train+n_val]
    test_idx = indices[n_train + n_val:]    
    
    y_train = y[train_idx]
    X_train = X[train_idx]
    X_test = X[test_idx]
    X_train_design = np.column_stack((
    np.ones(len(X_train)),
    X_train
    ))

    X_test_design = np.column_stack((
    np.ones(len(X_test)),
    X_test
    ))
    
    X_val = X[val_idx]
    X_test = X[test_idx]
    theta = np.linalg.lstsq(X_train_design, y_train, rcond=None)[0]
    test_predictions = X_test_design @ theta
    
    return test_predictions, train_idx, val_idx, test_idx
    
    """Split rows into train/val/test folds, fit something on the training fold, predict the test fold.
    
    Returns
    -------
    test_predictions : np.ndarray, shape (len(test_idx),)
    train_idx, val_idx, test_idx : 1-D integer arrays forming a partition of range(len(y))
    """