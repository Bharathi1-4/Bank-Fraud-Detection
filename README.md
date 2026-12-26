# Bank Fraud Detection
Educational machine-learning project using synthetic transactions, not real bank records.
## Run
Install Python 3, open a terminal in this folder, then:
```
python -m pip install -r requirements.txt
python main.py
```
On Windows, use `py` instead of `python` if needed.
The program trains a Random Forest, evaluates a held-out test set and writes results.txt.
## Files
- main.py: data loading, training and evaluation
- dataset/transactions.csv: 2,000 synthetic labeled transactions
- requirements.txt: dependency
- Project_Report.pdf and Project_Presentation.pptx: project documentation
## Features
amount: transaction amount; hour: 0–23; transactions_24h: count in past day;
account_age_days: age of account; fraud: 1 for synthetic fraud, 0 for normal.
## Limitations
Labels and features are generated using artificial rules. Results are not evidence of
real-world banking performance. Do not use for actual financial decisions.
Run the code yourself and capture the terminal output for submission screenshots.
Check mentor requirements and obtain approval before submission.
