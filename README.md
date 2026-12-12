# Business Expense Tracker & Analyzer
https://business-expense-tracker-ymnfwfgeugfrwkcjqunrye.streamlit.app/

A Python and Streamlit-based application designed to record, monitor, and analyze income and expenses through an interactive dashboard.

## Project Overview

The Business Expense Tracker & Analyzer combines sample financial transaction data with user-entered transactions to demonstrate basic financial tracking and analysis.

The application helps users explore transaction activity, understand income and expense patterns, and monitor monthly financial activity.

## Key Features

- **Overview Dashboard:** Displays total income, total expenses, net balance, and expense category summaries.
- **Add Transaction:** Allows users to record new income or expense transactions.
- **Transaction History:** Displays transactions with filters for transaction type and data source.
- **Monthly Analysis:** Provides monthly income and expense comparisons and category-level expense analysis.
- **Local Data Storage:** Saves user-entered transactions in a separate CSV file.

## Dataset

**Source:** [Indian Banking Transactions 2019–2024 – Kaggle]

The original dataset contains 550,000 synthetic banking transactions. A reproducible random sample of 30,000 records was selected for this project.

The prepared dataset contains 15 columns, including transaction details and engineered features for monthly and yearly analysis.

### Data Preparation

- Selected relevant transaction columns.
- Checked missing values and duplicate records.
- Converted transaction dates into datetime format.
- Created month and year features.
- Mapped transaction directions into simplified income and expense categories.

**Classification assumption:** Debit transactions are treated as expenses, while Credit transactions are treated as income. This is a simplified assumption for demonstration and does not represent verified business accounting.

## Technologies Used

- Python
- Pandas
- Streamlit
- CSV for data storage
- GitHub for version control

## Project Structure

```text
Business_Expense_Tracker/
│
├── app.py
├── expense_tracker_data.csv
├── requirements.txt
└── README.md
```

The application creates `user_transactions.csv` when new transactions are recorded.

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/phantom-pixel0/business-expense-tracker.git
```

2. Open the project directory:

```bash
cd business-expense-tracker
```

3. Install the required packages:

```bash
python -m pip install -r requirements.txt
```

4. Run the application:

```bash
python -m streamlit run app.py
```

## Important Notes and Limitations

- The dataset contains synthetic banking records, not verified business accounting records.
- Debit-to-expense and credit-to-income mapping is a simplified demonstration assumption.
- Amounts are displayed in their original dataset units. No currency conversion is performed.
- User-entered transactions are stored separately from the imported sample dataset.
- The project is an academic demonstration and is not intended to replace professional accounting software.
- Local CSV storage is used; persistent storage on a hosted deployment is not guaranteed.

## Author

**FATIMA NUR**

## License

This project is intended for educational and portfolio demonstration purposes. Refer to the original Kaggle dataset page for its dataset licensing information.
