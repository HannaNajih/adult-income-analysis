def load_data(file_path):
    with open(file_path, 'r') as f:
        lines = f.readlines()

    header = [col.strip() for col in lines[0].split(',')]
    rows = []
    for line in lines[1:]:
        row = [col.strip() for col in line.strip().split(',')]
        if '?' in row:
            continue  # Skip rows with missing values
        try:
            row[0] = int(row[0])      # age
            row[2] = int(row[2])      # fnlwgt
            row[4] = int(row[4])      # education-num
            row[10] = int(row[10])    # capital-gain
            row[11] = int(row[11])    # capital-loss
            row[12] = int(row[12])    # hours-per-week
            rows.append(row)
        except ValueError:
            continue  # Skip rows with type issues
    return header, rows
