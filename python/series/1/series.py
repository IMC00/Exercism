def slices(series, length):
    result = []
    series_len = len(series)

    if series_len == 0:
        raise ValueError("series cannot be empty")
    if length > series_len:
        raise ValueError("slice length cannot be greater than series length")
    if length == 0:
        raise ValueError("slice length cannot be zero")
    if length < 0:
        raise ValueError("slice length cannot be negative")

    i = 0
    while i+length <= series_len:
        result.append(series[i:i+length])
        print(result)
        i += 1

    return result
