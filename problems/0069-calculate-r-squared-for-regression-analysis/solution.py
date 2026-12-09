
import numpy as np

def r_squared(y_true, y_pred):
    y_mean = np.mean(y_true)

    SSE_pred = 0
    SSE_mean = 0
    for i in range(len(y_true)):
        SSE_pred += (y_pred[i]-y_true[i])**2
        SSE_mean += (y_true[i]-y_mean)**2
    return 1-(SSE_pred/SSE_mean)
