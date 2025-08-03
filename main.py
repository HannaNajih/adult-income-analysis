from loader import load_data
from analysis import generate_correlation_matrix, analyze_correlation_with_income, analyze_categoricals
from plots import text_histogram

def main():
    header, rows = load_data("../data/adult.csv")

    generate_correlation_matrix(rows)
    analyze_correlation_with_income(rows)
    analyze_categoricals(rows, header)

    # Optional: print histogram of hours-per-week for >50K earners
    high_income_hours = [row[12] for row in rows if row[14] == '>50K']
    print("\n--- Histogram of hours-per-week for >50K ---")
    text_histogram(high_income_hours)

if __name__ == "__main__":
    main()
