# CMPSC 131 Final Project
# FinTrack Personal Finance Tracker

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

class Transaction:
    """Represents a single financial transaction."""

    def __init__(self, date: str, description: str,
                 category: str, amount: float):

        self.date = date
        self.description = description
        self.category = category
        self.amount = amount

    def to_line(self) -> str:
        # Convert the transaction back into the original file format.
        return (f"{self.date},{self.description},"
                f"{self.category},{self.amount:.2f}")

    def __str__(self)-> str:
        # Display the transaction in an organized format.
        return (f"{self.date:<12} "
                f"{self.description:<25} "
                f"{self.category:<18} "
                f"${self.amount:>10.2f}")


class BudgetTracker:
    """Stores transactions, budget limits, and financial analysis."""

    def __init__(self):
        self.transactions = []
        self.budget_limits = {}

    # ---------- Loading data ----------

    def load_from_file(self, filename: str) -> None:
        # Read each line and seperate the four transaction fields.
        with open(filename, "r") as file:
            for line in file:
                line = line.strip()

                if line == "":
                    continue

                parts = line.split(",")

                date = parts[0]
                description = parts[1]
                category = parts[2]
                amount = float(parts[3])

                transaction = Transaction(
                    date, description, category, amount
                )

                self.transactions.append(transaction)

        print("Transactions loaded successfully.")

    def add_transaction(self, date: str, description: str,
                        category: str, amount: float) -> None:
        # Create a new transaction and add it to the list.
        transaction = Transaction(
            date, description, category, amount
        )

        self.transactions.append(transaction)

        print("Transaction added successfully.")

    # ---------- Category summary ----------

    def category_totals(self) -> dict:
        totals = {}

        # Add the amounts of transactions in the same category.
        for transaction in self.transactions:
            category = transaction.category

            if category not in totals:
                totals[category] = 0.0

            totals[category] += transaction.amount

        return totals

    def set_budget_limit(self, category: str, limit: float) -> None:
        # Store or update the monthly limit for a category.
        self.budget_limits[category] = limit

        print(f"Budget for {category} set to ${limit:.2f}.")

    def category_summary_lines(self) -> list:
        totals = self.category_totals()
        monthly_totals = {}
        lines = []

        lines.append("\n===== Category Summary =====")
        lines.append(
            f"{'Category':<18}{'Total':>12}"
            f"{'Budget':>12}{'Used':>12} Status"
        )

        # Calculate seperate totals for each month and year.
        for transaction in self.transactions:
            date_parts = transaction.date.split("/")
            month = date_parts[0]
            year = date_parts[2]

            key = (transaction.category, year, month)

            if key not in monthly_totals:
                monthly_totals[key] = 0.0

            monthly_totals[key] += transaction.amount

        for category in sorted(totals):
            total = totals[category]
            status = ""
            budget_text = "N/A"
            percent_text = "N/A"

            if category in self.budget_limits:
                limit = self.budget_limits[category]
                budget_text = f"${limit:.2f}"
                highest_spending = 0.0

                # Find the highest monthly spending in this category.
                for key in monthly_totals:
                    if key[0] == category:
                        spending = -monthly_totals[key]

                        if spending > highest_spending:
                            highest_spending = spending

                if limit > 0:
                    percent = highest_spending / limit * 100
                    percent_text = f"{percent:.1f}%"

                if highest_spending > limit:
                    status = "*** OVER BUDGET ***"
                else:
                    status = "Within budget"

            lines.append(
                f"{category:<18}${total:>11.2f}"
                f"{budget_text:>12}{percent_text:>12}   {status}"
            )

        return lines

    def print_category_summary(self) -> None:
        # Print each line of the category summary.
        for line in self.category_summary_lines():
            print(line)

    # ---------- Monthly matrix (2d lists) ----------

    def build_monthly_matrix(self) -> tuple:
        categories = sorted(self.category_totals())
        matrix = []

        # Create one row in 12 months for every category.
        for category in categories:
            row = []

            for month in range(12):
                row.append(0.0)

            matrix.append(row)

        # Place each transaction in its category and month.
        for transaction in self.transactions:
            row_index = categories.index(transaction.category)

            month = int(transaction.date.split("/")[0])
            column_index = month - 1

            matrix[row_index][column_index] += transaction.amount

        return categories, matrix

    def monthly_matrix_lines(self) -> list:
        categories, matrix = self.build_monthly_matrix()
        lines = []

        lines.append("\n===== Monthly Spending Matrix =====")

        header = f"{'Category':<18}"

        for month in MONTHS:
            header += f"{month:>11}"

        lines.append(header)

        # Format every row of the two-dimensional list.
        for i in range(len(categories)):
            row_text = f"{categories[i]:<18}"

            for j in range(12):
                row_text += f"{matrix[i][j]:>11.2f}"

            lines.append(row_text)

        return lines

    def print_monthly_matrix(self) -> None:
        for line in self.monthly_matrix_lines():
            print(line)

    # ---------- Two-pointer refund matching ----------

    def find_refund_matches(self) -> list:
        # Sort a copy so the original transaction list is unchanged.
        sorted_transactions = sorted(
            self.transactions,
            key=lambda transaction: transaction.amount
        )

        matches = []

        left = 0
        right = len(sorted_transactions) - 1

        # Move two pointers toward each other.
        while left < right:

            purchase = sorted_transactions[left]
            refund = sorted_transactions[right]

            # A purchase must be negative and a refund positive.
            if purchase.amount >= 0 or refund.amount <= 0:
                break

            total = purchase.amount + refund.amount

            # Check whether the amounts cancel each other out.
            if abs(total) < 0.01:
                matches.append((purchase, refund))

                left += 1
                right -= 1

            elif total < 0:
                left += 1
            else:
                right -= 1

        return matches

    # ---------- Recursive binary search by date ----------

    def find_transactions_by_date(self, target_date: str) -> list:

        # Convert dates into year, month, day order for sorting.
        def date_key(date):
            parts = date.split("/")

            return (int(parts[2]),
                    int(parts[0]),
                    int(parts[1]))

        sorted_transactions = sorted(
            self.transactions,
            key=lambda transaction: date_key(transaction.date)
        )

        target = date_key(target_date)

        # Recursive helper function searches a smaller range each time.
        def binary_search(low, high):

            # Base case: no transactions remain in the search range.
            if low > high:
                return []

            middle = (low + high) // 2

            middle_date = date_key(
                sorted_transactions[middle].date
            )

            if middle_date == target:
                # Search both sides for other transactions on this date.
                return (
                    binary_search(low, middle - 1)
                    + [sorted_transactions[middle]]
                    + binary_search(middle + 1, high)
                )

            elif target < middle_date:
                return binary_search(low, middle - 1)
            else:
                return binary_search(middle + 1, high)

        return binary_search(0, len(sorted_transactions) - 1)

    # ---------- Export / Save / Load ----------

    def export_report(self, filename: str) -> None:

        # Write the category summary and monthly matrix to a text file.
        with open(filename, "w") as file:

            file.write("FinTrack Financial Report\n")

            for line in self.category_summary_lines():
                file.write(line + "\n")

            for line in self.monthly_matrix_lines():
                file.write(line + "\n")

        print(f"Report exported to {filename}.")

    def save_session(self, filename: str) -> None:

        # Save transactions and budget limits in seperate sections.
        with open(filename, "w") as file:

            file.write("[TRANSACTIONS]\n")

            for transaction in self.transactions:
                file.write(transaction.to_line() + "\n")

            file.write("[BUDGETS]\n")

            for category in self.budget_limits:
                limit = self.budget_limits[category]

                file.write(f"{category},{limit:.2f}\n")

        print(f"Session saved to {filename}.")

    def load_session(self, filename: str) -> None:

        # Temporary collections prevent losing the current session
        # if an error occurs while reading the save file.
        transactions = []
        budget_limits = {}
        section = ""

        with open(filename, "r") as file:

            for line in file:
                line = line.strip()

                if line == "":
                    continue

                if line == "[TRANSACTIONS]":
                    section = "transactions"

                elif line == "[BUDGETS]":
                    section = "budgets"

                elif section == "transactions":
                    parts = line.split(",")

                    transaction = Transaction(
                        parts[0],
                        parts[1],
                        parts[2],
                        float(parts[3])
                    )

                    transactions.append(transaction)

                elif section == "budgets":
                    parts = line.split(",")

                    category = parts[0]
                    limit = float(parts[1])

                    budget_limits[category] = limit

        # Replace the current data with the saved data.
        self.transactions = transactions
        self.budget_limits = budget_limits

        print("Session loaded successfully.")

# ---------- Functions and input validation ----------

def get_valid_amount(prompt: str) -> float:

    # Keep asking until the user enters a valid number.
    while True:
        try:
            amount = float(input(prompt))

            if amount != amount or abs(amount) == float("inf"):
                print("Please enter a finite number.")
            else:
                return amount

        except ValueError:
            print("Invalid amount. Please enter a number.")

def get_valid_date(prompt: str) -> str:

    # Check that the date follows the required format.
    while True:
         date = input(prompt).strip()
         parts = date.split("/")

         if len(parts) == 3:

            if (len(parts[0]) == 2
                    and len(parts[1]) == 2
                    and len(parts[2]) == 4
                    and parts[0].isdigit()
                    and parts[1].isdigit()
                    and parts[2].isdigit()):

                month = int(parts[0])
                day = int(parts[1])
                year = int(parts[2])

                if 1 <= month <= 12 and year > 0:

                    days = [31, 28, 31, 30, 31, 30,
                            31, 31, 30, 31, 30, 31]

                    # Account for leap years.
                    if year % 400 == 0 or (
                        year % 4 == 0 and year % 100 != 0
                    ):
                        days[1] = 29

                    if 1 <= day <= days[month - 1]:
                        return date

         print("Invalid date. Use MM/DD/YYYY.")

def get_valid_text(prompt: str) -> str:

    # Commas are not allowed because they seperate file fields.
    while True:
        value = input(prompt).strip()

        if value != "" and "," not in value:
            return value

        print("Enter a nonempty value without commas.")

# ---------- Main menu ----------

def main() -> None:

    tracker = BudgetTracker()

    # Continue displaying the menu until the user quits.
    while True:
        
        print("\n===== FinTrack Menu =====")
        print("1. Load transactions from file")
        print("2. View all transactions")
        print("3. Add a new transaction")
        print("4. Category summary")
        print("5. Monthly spending matrix")
        print("6. Set a budget limit")
        print("7. Find refund/purchase matches")
        print("8. Search for a transaction by date")
        print("9. Export report to file")
        print("10. Save session")
        print("11. Load session")
        print("12. Quit")

        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":

                filename = input(
                    "Enter filename (transactions.txt): "
                ).strip()

                if filename == "":
                    filename = "transactions.txt"

                tracker.load_from_file(filename)

                print(
                    f"Total transactions: "
                    f"{len(tracker.transactions)}"
                )

            elif choice == "2":

                if len(tracker.transactions) == 0:
                    print("No transactions available.")

                else:
                    print("\n===== All Transactions =====")

                    print(
                        f"{'Date':<12} "
                        f"{'Description':<25} "
                        f"{'Category':<18} "
                        f"{'Amount':>11}"
                    )

                    for transaction in tracker.transactions:
                        print(transaction)

            elif choice == "3":

                date = get_valid_date(
                    "Enter date (MM/DD/YYYY): "
                )

                description = get_valid_text(
                    "Enter description: "
                )

                category = get_valid_text(
                    "Enter category: "
                )

                amount = get_valid_amount(
                    "Enter amount: "
                )

                tracker.add_transaction(
                    date, description, category, amount
                )

            elif choice == "4":

                tracker.print_category_summary()

            elif choice == "5":

                tracker.print_monthly_matrix()

            elif choice == "6":

                category = get_valid_text(
                    "Enter category: "
                )

                limit = get_valid_amount(
                    "Enter monthly budget limit: "
                )

                while limit < 0:
                    print("Budget cannot be negative.")

                    limit = get_valid_amount(
                        "Enter monthly budget limit: "
                    )

                tracker.set_budget_limit(category, limit)

            elif choice == "7":

                matches = tracker.find_refund_matches()

                print("\n===== Refund/Purchase Matches =====")

                if len(matches) == 0:
                    print("No matching refunds found.")

                else:
                    for purchase, refund in matches:

                        print("\nPurchase:", purchase)
                        print("Refund:  ", refund)

                    print(f"\nTotal matches: {len(matches)}")

            elif choice == "8":

                target_date = get_valid_date(
                    "Enter date to search (MM/DD/YYYY): "
                )

                results = tracker.find_transactions_by_date(
                    target_date
                )

                if len(results) == 0:
                    print("No transactions found on that date.")

                else:
                    print(f"\nTransactions on {target_date}:")

                    for transaction in results:
                        print(transaction)

            elif choice == "9":

                filename = input(
                    "Enter report filename: "
                ).strip()

                if filename == "":
                    filename = "report.txt"

                tracker.export_report(filename)

            elif choice == "10":

                filename = input(
                    "Enter save filename: "
                ).strip()

                if filename == "":
                    filename = "session.txt"

                tracker.save_session(filename)

            elif choice == "11":

                filename = input(
                    "Enter saved session filename: "
                ).strip()

                if filename == "":
                    filename = "session.txt"

                tracker.load_session(filename)

            elif choice == "12":

                print("Goodbye!")
                break

            else:
                print("Invalid option. Choose 1 through 12.")

        except FileNotFoundError:
            print("File not found. Check the filename.")

        except (ValueError, IndexError):
            print("Invalid data or file format.")

        except OSError:
            print("Unable to read or write the file.")


if __name__ == "__main__":
    main()