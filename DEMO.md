
# FinTrack Project Demo

## 1. Main Menu

![Main Menu](demo/01_main_menu.png)

The main menu displays all 12 available functionalities
of the FinTrack program.

## 2. Load Transactions

![Load Transactions](demo/02_load_transaction.png)

The program successfully loads transactions from
the transactions.txt file.

## 3. View Transactions

![View Transactions Part 1](demo/03_view_transaction_1.png)
![View Transactions Part 2](demo/03_view_transaction_2.png)
![View Transactions Part 3](demo/03_view_transaction_3.png)

The program displays all transactions in an
organized format.

## 4. Add Transactions

![Add Transactions](demo/04_add_transaction.png)

The program rejects an invalid transaction amount and repeatedly prompts the user until a valid number amount is entered. The new transaction is then added to the list.

## 5. Category Summary

![Category Summary](demo/05_category_summary_1.png)
![Category Summary](demo/05_category_summary_2.png)

A monthly budget limit of $100 is assigned to the Groceries category and stored in the budget_limits dictionary.

## 6. Monthly Spending Matrix

![Monthly Spending Matrix](demo/06_monthly_matrix_1.png)
![Monthly Spending Matrix](demo/06_monthly_matrix_2.png)

The category summary uses a dictionary to calculate transaction totals and compares monthly spending against established budget limits. Groceries is flagged for exceeding $100 monthly budget.

## 7. Set Budget Limit

![Set Budget Limit](demo/07_set_budget.png)

The monthly spending matrix uses a two-dimensional list to organize transaction totals by category and month. Each row represents a category, and each column represents one of the 12 months.

## 8. Find Refund/Purchase Matches

![Find Refund/Purchase Matches](demo/08_find_refunds_1.png)
![Find Refund/Purchase Matches](demo/08_find_refunds_2.png)

The program sorts transactions by amount and uses the two-pointer technique to identify purchase and refund pairs whose amounts cancel each other out.

## 9. Search Transaction by Date

![Search Transaction by Date](demo/09_transaction_by_date.png)

A recursive binary search locates all transactions occurring on March 16, 2026, including both the textbook purchase and its refund.

## 10. Export Report to File

![Export Report to File](demo/10_export_report.png)

FinTrack exports the category summary and monthly spending matrix into a readable text file named report.txt.

## 11. Save Session

![Save Session](demo/11_save_session.png)

The program saves all 38 transactions, including the newly added transaction, and the current budget limits into a plain-text session file.

## 12. Load Session

![Load Session](demo/12_load_session.png)

The saved session is successfully restored after restarting the application. Previously added transactions and established budget limits remain available, demonstrating file persistence.

## 13. Quit Session

![Quit Session](demo/13_quit_session.png)

The quit command terminates the main menu loop. Restarting the program creates a new BudgetTracker object with an empty transaction list and budget dictionary.