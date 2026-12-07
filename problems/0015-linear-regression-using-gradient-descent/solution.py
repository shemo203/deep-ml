import numpy as np

def linear_regression_gradient_descent(X: np.ndarray, y: np.ndarray, alpha: float, iterations: int) -> np.ndarray:
    """
    Perform linear regression using gradient descent.

    Args:x
        X: Feature matrix of shape (m, n) where first column is all ones (for intercept)
        y: Target vector of shape (m,)
        alpha: Learning rate
        iterations: Number of gradient descent iterations
    
    Returns:
        Learned weights as a 1D array of shape (n,)
    """
    m, n = X.shape
    y = y.reshape(-1, 1)  # Ensure y is a column vector
    theta = np.zeros((n, 1))  # Initialize weights to zeros
    prediction = X @ theta
    size = len(prediction)
    SSE = 0
    for i in range(size):
        SSE += (y[i] - prediction[i])**2
    MSE = (1/size) * SSE
    loss_function = (1/2)*MSE
    theta_new = 0
    for i in range(iterations):
        prediction = X @ theta
        grad_loss = (1/m) * X.T @ (prediction - y)
        theta = theta - grad_loss*alpha


    return theta.flatten()