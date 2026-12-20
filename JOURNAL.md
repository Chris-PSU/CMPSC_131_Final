CMPSC 131 Final Project
FinTrack Developer Journal

Milestone 1 - Classes, File Parsing, and Menu
    
    Entry 1 - November 20, 2026
        Topic: Creating the Transaction and BudgetTracker Classes
        
        Challenge: Understanding how the Transaction and BudgetTracker classes would work together. I needed to understand how to store individual transactions while also keeping track of all the transactions in the program.
        
        Debugging Process: I reviewed the starter code and broke down the purpose of each class

        Resolution: The solution was to use the Transaction class to store the date, description, category, and amount of each transaction.


    Entry 2 - November 29, 2026
        Topic: Loading and Displaying Transactions

        Challenge: Figuring out how to read information from the transactions.txt file without using the CSV module.

        Debugging Process: I looked at the format of the transaction.txt file and worked through how the strip() and split() methods could seperate information.

        Resolution: The solution was to read the file one line at a time and seperate each line by its commas.



Milestone 2 - Category Summary, Monthly Matrix, and Recursion

    Entry 3 - December 2, 2026
        Topic: Category Totals and Budget Limits

        Challenge: Calculating the category totals was challenging because the transaction file had both positive and negative amounts.

        Debugging Process: I reviewed how dictionaries store information using keys and values.

        Resolution: The solution was to use a dictionary to accumulate transaction amounts by category and a seperate dictionary to store monthly budget limits.


    Entry 4 - December 4, 2026
        Topic: Monthly Spending Matrix and Recursive Binary Search

        Challenge: The monthly spending matrix and recursive binary search were two of the more difficult concepts in the project.

        Debugging Process: For the monthly matrix, I reviewed how rows and columns are accessed using list indexes. Since Python starts indexing at zero, I needed to subtract one from the month number to access the correct column. For the recursive binary search, I reviewed how a sorted list can be divided into smaller sections until the target value is found.

        Resolution: The monthly matrix uses rows for categories and twelve columns representing the months of the year. The recursive binary cearch sorts transactions by date and repeatedly narrows the search range to locate matching transactions. These features helped me better understand two-dimensional lists and recursion.



Milestone 3 - Refund Matching, Saving, and Documentation

    Entry 5 - December 9, 2026
        Topic: Refund Matching and Date Validation

        Challenge: The two-pointer technique was challenging because I needed to find matching purchases and refunds without using nested loops.

        Debugging Process: I looked at how sorting transactions by amount allows two pointers to start at opposite ends of the list and the structure of the while loop and conditional statements.

        Resolution: The refund matching appproach uses two pointers to identify negative and positive amounts that approximatley cancel each other out.


    Entry 6 - December 11, 2026
        Topic: Final Testing, Documentation, and GitHub Demonstration

        Challenge: Figuring out how to upload screenshots into GitHub Codespaces and display multiple screenshots under the same numbered section in a Markdown file.

        Debugging Process: I reviewed how Markdown uses relative file paths to display images. I learned that the filenames in the Markdown document must exactly match the filenames inside the demo folder.

        Resolution: The demonstration is organized with numbered headings, references to screenshots, and captions explaining each funtionality.