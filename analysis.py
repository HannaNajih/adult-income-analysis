def mean(values):
    if not values:
        return 0.0
    return sum(values) / len(values)

def variance(values):
    if not values:
        return 0.0
    m = mean(values)
    return sum((x - m) ** 2 for x in values) / len(values)

def stddev(values):
    return variance(values) ** 0.5

def covariance(x, y):
    if not x or not y or len(x) != len(y):
        return 0.0
    m_x = mean(x)
    m_y = mean(y)
    return sum((a - m_x) * (b - m_y) for a, b in zip(x, y)) / len(x)

def correlation(x, y):
    std_x = stddev(x)
    std_y = stddev(y)
    if std_x == 0 or std_y == 0:
        return 0.0
    return covariance(x, y) / (std_x * std_y)

def clean_label(label):
    if label is None:
        return ""
    return label.strip().replace('"', '').replace("'", "").replace('.', '')

def generate_correlation_matrix(rows):
    numeric_indices = {
        'age': 0,
        'fnlwgt': 2,
        'education-num': 4,
        'capital-gain': 10,
        'capital-loss': 11,
        'hours-per-week': 12
    }

    print("\n--- Correlation Matrix ---")
    # Extract and convert to float, skip rows with missing/invalid values gracefully
    data = {}
    for name, i in numeric_indices.items():
        col_values = []
        for row in rows:
            try:
                col_values.append(float(row[i]))
            except (ValueError, IndexError):
                continue
        data[name] = col_values

    for name1 in data:
        for name2 in data:
            corr = correlation(data[name1], data[name2])
            print(f"{name1} vs {name2}: {round(corr, 3)}")

def analyze_correlation_with_income(rows):
    income_encoded = [1 if clean_label(row[14]) == '>50K' else 0 for row in rows]
    numeric_indices = {
        'age': 0,
        'fnlwgt': 2,
        'education-num': 4,
        'capital-gain': 10,
        'capital-loss': 11,
        'hours-per-week': 12
    }

    print("\n--- Correlation with Income ---")
    for name, idx in numeric_indices.items():
        values = []
        for row in rows:
            try:
                values.append(float(row[idx]))
            except (ValueError, IndexError):
                continue

        corr = correlation(values, income_encoded)
        print(f"{name}: correlation with income = {round(corr, 3)}")

def analyze_categoricals(rows, header):
    cat_indices = [1, 3, 5, 6, 7, 8, 9, 13]  # categorical column indices excluding income
    valid_labels = ['<=50K', '>50K']

    for idx in cat_indices:
        cat_name = header[idx]
        freq = {}

        for row in rows:
            try:
                key = clean_label(row[idx])
                label = clean_label(row[14])
            except IndexError:
                continue  # skip malformed rows

            if label not in valid_labels:
                continue  # skip unknown labels

            if key not in freq:
                freq[key] = {'<=50K': 0, '>50K': 0}
            freq[key][label] += 1

        print(f"\n--- Frequency for {cat_name} ---")
        for k, v in freq.items():
            total = v.get('<=50K',0) + v.get('>50K',0)
            if total > 0:
                high_pct = 100 * v.get('>50K',0) / total
                print(f"{k}: >50K={v.get('>50K',0)}, <=50K={v.get('<=50K',0)}, high-income%={round(high_pct, 1)}%")
