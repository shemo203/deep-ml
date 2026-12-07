import numpy as np
def final_grade(scores, weights):
    return np.dot(scores,weights)/sum(weights)