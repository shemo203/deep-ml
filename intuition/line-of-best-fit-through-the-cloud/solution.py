def best_slope(xs, ys):
    num = 0
    dem = 0
    for i in range(len(xs)):
        num += xs[i]*ys[i]
        dem += xs[i]**2
    return num/dem

