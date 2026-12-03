import numpy as np
def shadow(arrow, direction):

    return np.dot(arrow, direction) / np.linalg.norm(direction)
