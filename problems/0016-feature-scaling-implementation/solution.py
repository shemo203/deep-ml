import numpy as np

def feature_scaling(data: np.ndarray) -> (np.ndarray, np.ndarray):
    mean_data = np.mean(data, axis = 0)
    std_data = np.std(data, axis = 0, ddof = 0)
    standardized_data = (data - mean_data)/std_data

    max_data = np.max(data, axis = 0)
    min_data = np.min(data, axis = 0)
    normalized_data = (data - min_data)/(max_data-min_data)
    return standardized_data, normalized_data