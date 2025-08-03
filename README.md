# Income Classification Analysis on the Adult Dataset

This project performs exploratory data analysis (EDA) and statistical insights on the [Adult Income Dataset](https://archive.ics.uci.edu/ml/datasets/adult), also known as the "Census Income" dataset. The analysis includes correlation matrices, categorical variable statistics, and text-based histogram visualizations. All code is implemented with Python for transparency and educational value.

## Table of Contents

- [Project Overview](#project-overview)
- [Dataset](#dataset)
- [Features Extracted](#features-extracted)
- [Implemented Analyses](#implemented-analyses)
- [Installation and Setup](#installation-and-setup)
- [Usage](#usage)
- [Sample Output](#sample-output)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)
- [Acknowledgements](#acknowledgements)

## Project Overview

- **Goal:**  
  Analyze the Adult dataset to understand which numerical and categorical features are associated with income above or below $50,000, using statistical summaries, correlation matrices, and frequency tables.
- **Key Functions:**  
  - Compute correlations between features and income level.
  - Print categorical distributions by income bracket.
  - Display text-based histograms for selected attributes.

## Dataset

- **Source:** UCI Machine Learning Repository ([link](https://archive.ics.uci.edu/ml/datasets/adult))
- **Description:** Contains census data such as age, education, occupation, hours-per-week, and income bracket. The target variable is binary: `<=50K` or `>50K` annual income.
- **Fields:**  
  See the [dataset documentation](https://archive.ics.uci.edu/ml/datasets/adult) for detailed information.

## Features Extracted

- **Numerical:**  
  `age`, `fnlwgt`, `education-num`, `capital-gain`, `capital-loss`, `hours-per-week`
- **Categorical:**  
  `workclass`, `education`, `marital-status`, `occupation`, `relationship`, `race`, `sex`, `native-country`

## Implemented Analyses

- **Correlation Matrix:**  
  Calculates pairwise correlation coefficients among all numerical features.
- **Correlation With Income:**  
  Computes the correlation between each numerical feature and the target income category.
- **Categorical Variable Distributions:**  
  Generates frequency tables showing the proportion of `>50K` and `<=50K` for each value of categorical features.
- **Text Histogram:**  
  Prints text-based histograms for the distribution of features such as `hours-per-week` for selected groups.
- **Missing/Invalid Data Handling:**  
  Skips or handles rows with missing or malformed values to prevent errors.

## Installation and Setup

git clone https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY_NAME.git
cd YOUR_REPOSITORY_NAME


2. **Install Dependencies:**
- Python 3.6+
- No external libraries required for basic analysis (built-in Python)
- Optional for extended visualizations:  
  ```
  pip install matplotlib pandas
  ```

3. **Prepare the Data:**
- Download `adult.data` and `adult.test` from the [UCI repository](https://archive.ics.uci.edu/ml/datasets/adult)
- Place data files inside a `data/` directory or update paths accordingly.

## Usage

Run the main script via the command line:

python main.py


This executes:

- Correlation matrix generation.
- Categorical feature frequency analysis.
- Text-based histogram plotting (gracefully handles empty data).

## Sample Output

--- Correlation Matrix ---
age vs age: 1.0
age vs education-num: 0.033
...

--- Correlation with Income ---
age: correlation with income = 0.231
education-num: correlation with income = 0.334
...

--- Frequency for workclass ---
Private: >50K=3761, <=50K=13624, high-income%=21.6%
...

--- Histogram of hours-per-week for >50K ---
No data provided for histogram.


## Project Structure

├── data/

│   └── adult.data

├── src/

│   ├── main.py

│   ├── plots.py

│   └── [other_analysis_files.py]

├── README.md

└── [other files]

- `main.py` — Entry point.
- `plots.py` — Histogram & visualization helpers.
- `data/` — Data files (not included).

## Contributing

Feel free to open issues or pull requests. Contributions and suggestions are welcome.

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

## Acknowledgements

- UCI Machine Learning Repository for providing the Adult Dataset.
- Open source Python community.

---

*Replace placeholders like `YOUR_GITHUB_USERNAME` and `YOUR_REPOSITORY_NAME` with your actual details before publishing.*


1. **Clone the Repository:**
