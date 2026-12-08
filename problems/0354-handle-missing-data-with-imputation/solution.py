import numpy as np
from scipy import stats

def impute_missing_data(data: np.ndarray, strategy: str = 'mean') -> np.ndarray:
    result = data.copy()
    
    for column_index in range(result.shape[1]):
        column = result[:, column_index]
        missing_mask = np.isnan(column)
        valid_mask = ~missing_mask        
        valid_values = column[valid_mask]

        if strategy == "mean":
            replacement = np.mean(valid_values)

        if strategy == "median":
            replacement = np.median(valid_values)
        
        if strategy == "mode":
            unique, counts = np.unique(valid_values, return_counts=True)
            index = np.argmax(counts)
            replacement = column[index]

        column[missing_mask] = replacement

    return result

        