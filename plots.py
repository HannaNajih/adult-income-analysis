def text_histogram(data, bins=10):
    if not data:
        print("No data provided for histogram.")
        return

    min_val = min(data)
    max_val = max(data)
    bin_size = (max_val - min_val) / bins
    hist = [0] * bins

    for x in data:
        idx = int((x - min_val) / bin_size)
        if idx == bins:  # Include the max value in the last bin
            idx = bins - 1
        hist[idx] += 1

    max_height = max(hist)
    for i in range(bins):
        bar_length = (hist[i] * 40) // max_height if max_height > 0 else 0
        bar = '#' * bar_length
        range_start = min_val + i * bin_size
        print(f"{range_start:6.1f}: {bar}")
