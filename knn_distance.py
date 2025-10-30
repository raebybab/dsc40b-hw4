def knn_distance(arr, q, k):
    distances = [(abs(x - q), x) for x in arr]
    distances.sort(key=lambda pair: pair[0])
    kth_distance, kth_value = distances[k - 1]

    return (kth_distance, kth_value)