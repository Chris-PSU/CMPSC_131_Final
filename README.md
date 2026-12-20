# CMPSC 131 Final Project
# FinTrack Personal Finance Tracker Demo


# FinTrack - Personal Finance Tracker

## Project Description

FinTrack is a personal finance tracking application
created using Python for my CMPSC 131 final project.
The purpose of this program is to help users organize
their financial transactions, track spending, set
monthly budgets, and identify possible refunds.

The program reads financial transactions from a text
file and allows users to interact with their data
through a menu in the terminal.

This project applies programming concepts learned
throughout the semester to a real-world financial
tracking application.

## Program Features

- Load financial transactions from a text file.
- View all transactions in an organized format.
- Add new transactions with input validation.
- Calculate transaction totals by category.
- Set and update monthly budget limits.
- Identify categories that exceed their budgets.
- Display spending across all 12 months.
- Find purchase and refund matches using the
  two-pointer technique.
- Search for transactions by date using recursive
  binary search.
- Export financial reports to a text file.
- Save and load previous sessions.
- Exit the program through the main menu.

## Setup and Run Instructions

### Requirements

- Python 3
- A terminal or GitHub Codespaces
- The fintrack.py file
- The transactions.txt file

No additional Python packages are required.

### Running the Program

1. Open the project repository in GitHub Codespaces.
2. Make sure fintrack.py and transactions.txt are
   located in the same folder.
3. Open a new terminal.
4. Enter the following command:

   ```bash
   python3 fintrack.py
   ```

5. The FinTrack main menu will appear.
6. Select option 1 to load the transactions.
7. Enter transactions.txt as the filename.
8. Select a menu option to use the program.

## Command List

| Option | Command | Description |
|--------|---------|-------------|
| 1 | Load transactions | Reads transactions from a text file. |
| 2 | View transactions | Displays all stored transactions. |
| 3 | Add transaction | Allows the user to add a new transaction. |
| 4 | Category summary | Displays category totals and budget warnings. |
| 5 | Monthly matrix | Displays transaction totals for all 12 months. |
| 6 | Set budget limit | Sets or updates a monthly category budget. |
| 7 | Refund matching | Finds possible purchase and refund pairs. |
| 8 | Search by date | Finds transactions using recursive binary search. |
| 9 | Export report | Writes a financial report to a text file. |
| 10 | Save session | Saves transactions and budget limits. |
| 11 | Load session | Restores previously saved data. |
| 12 | Quit | Ends the program. |

## Data File Format

The program reads financial information from
transactions.txt.

Each line contains four values separated by commas:

```text
MM/DD/YYYY,description,category,amount
```

Examples:

```text
01/05/2026,Grocery Mart,Groceries,-86.47
01/07/2026,Apartment Rent,Rent,-950.00
03/16/2026,Textbook Store,Shopping,-120.00
03/16/2026,Textbook Refund,Shopping,120.00
```

Negative amounts represent expenses, while positive
amounts represent income or refunds.

The program uses strip() and split() to separate
the information from each line. The csv module
is not used.

## Programming Concepts Used

### Variables, Expressions, and Statements

Variables store transaction information, financial
amounts, budget limits, and calculated totals.
Expressions are used to calculate spending and
percentages of budgets used.

### Functions and Conditionals

Functions and methods divide the program into
smaller tasks. Conditional statements determine
which menu option the user selects and whether
a category exceeds its budget.

### Definite Iteration

For loops and range() are used to process
transactions, calculate totals, and construct
the monthly spending matrix.

### Indefinite Iteration

While loops keep the main menu running until
the user quits. They are also used to repeatedly
request valid input.

### Strings

String methods are used to separate transaction
data, remove unnecessary whitespace, and format
the terminal output.

### Lists

A list stores all Transaction objects.
Lists are also used when sorting and searching
transactions.

### Two-Pointer Technique

Transactions are sorted by amount. Two pointers
move toward each other to find negative and
positive amounts that approximately cancel out.

This avoids using a nested loop to compare every
possible pair of transactions.

### Dictionaries

Dictionaries store category totals and monthly
budget limits. Category names are used as keys.

### Two-Dimensional Lists

The monthly spending matrix uses a two-dimensional
list. Each row represents a category, and each
column represents a month from January to December.

### Recursion

A recursive binary search is used to find
transactions on a specific date. The search
repeatedly divides the sorted transaction list
into smaller sections.

### Files

File operations are used to load transactions,
export reports, save sessions, and restore
previously saved information.

### Classes

The program uses two classes:

- Transaction: Stores the date, description,
  category, and amount of a single transaction.

- BudgetTracker: Stores transactions and budget
  limits and performs financial calculations.

## Saving and Loading Sessions

The save session feature stores transactions and
budget limits in a plain-text file.

The save file contains two sections:

```text
[TRANSACTIONS]
01/05/2026,Grocery Mart,Groceries,-86.47
[BUDGETS]
Groceries,100.00
```

Option 10 saves the current session.
Option 11 loads the saved session and restores
the transactions and budget limits.

## Report Export

Option 9 allows the user to export a financial
report to a text file.

The report includes:

- Category totals
- Monthly budget limits
- Percentage of budget used
- Over-budget warnings
- Monthly spending matrix

The user can choose the filename for the report.

## Known Issues and Limitations

- The program operates through the terminal and
  does not have a graphical user interface.
- The program does not connect to real bank accounts.
- Refund matching is based on transaction amounts,
  so a matching pair is not necessarily a confirmed
  refund.
- Loading the same transaction file multiple times
  can create duplicate transactions.
- Descriptions and category names cannot contain
  commas because commas separate the data fields.
- Category names are case-sensitive.
- The monthly matrix combines transactions from
  the same calendar month across different years.
- Category totals include both negative expenses
  and positive income or refunds.
- Budget warnings are based on the highest monthly
  net spending for each category.
- The program is designed for correctly formatted
  transaction and session files.

## Project Files

- fintrack.py - Main Python application.
- final_starter_code.py - Original starter code.
- transactions.txt - Provided financial data.
- README.md - Project documentation.
- JOURNAL.md - Developer journal.
- DEMO.md - Demonstration of program functionality.
- demo/ - Folder containing demonstration screenshots.

## Program Demonstration

The program demonstration contains captioned
screenshots showing the implemented functionalities.

[View the FinTrack Demo](DEMO.md)

## Developer Journal

The developer journal documents challenges,
debugging attempts, and solutions encountered
throughout the development of this project.

[View the Developer Journal](JOURNAL.md)

## Conclusion

This project demonstrates how Python programming
concepts can be combined to create a practical
personal finance application. FinTrack allows
users to organize transactions, monitor spending,
manage budgets, and save financial information.

## Author

Christian Alkhoury

Penn State University

CMPSC 131