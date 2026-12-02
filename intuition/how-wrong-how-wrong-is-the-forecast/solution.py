def wrongness(forecast, actual):
    res = 0
    for i in range(len(forecast)):
        res += (actual[i] - forecast[i])**2
    return res/(len(forecast))
    
