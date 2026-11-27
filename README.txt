STUDENT FINANCE MANAGER
=======================

WHAT THIS PROGRAM DOES
- Records income such as pocket money and allowance.
- Records expenses such as food, travel and shopping.
- Calculates total income, expenses and remaining balance.
- Displays all transactions.
- Filters transactions by month.
- Saves a monthly budget.
- Analyses monthly spending by category and shows the highest spending category.
- Warns the user when monthly spending goes over the budget.

HOW TO RUN IN VS CODE
1. Extract Student_Finance_Manager.zip.
2. Open the extracted Student_Finance_Manager folder in VS Code.
3. Select Terminal > New Terminal.
4. Type: python main.py
   If that does not work on Windows, try: py main.py

HOW TO USE
1. Choose an option by typing its number.
2. Add income first, such as pocket money.
3. Add expenses, such as food or travel.
4. Choose View Balance to see the remaining amount.
5. Set Monthly Budget to enter your spending limit for this month.
6. Choose View Monthly Expense Analysis to see category totals and budget status.
7. Choose View Transactions by Month to see a selected month. Use YYYY-MM, such as 2026-11.
8. Choose 8 to exit.

FILES CREATED AUTOMATICALLY
- transactions.csv stores all income and expense records.
- budget.csv stores the monthly budget.

IMPORTANT
- Keep main.py and both CSV files in the same folder.
- Do not delete the CSV files if you want to keep your records.
- The program uses only built-in Python modules: csv, os and datetime.
- The program records transactions using the computer's current date.
