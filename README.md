# Assignment 4: Python - File Handling

## Introduction

This assignment covers basic file handling in Python using sales records, product information and discount reports. It demonstrates reading, writing, appending and processing data in text files.

## Task 1: Write Sales Records to a File

- Created a list of five sales amounts.
- Used write mode to save each amount on a separate line in `sales_data.txt`.
- Closed the file, reopened it in read mode and displayed its contents.

## Task 2: Read File in Different Ways

- Used `read()` to display the entire file and `readline()` to read its first line.
- Used `readlines()`, `strip()` and `int()` to convert the sales records into a list of integers.

## Task 3: Append New Sales

- Used append mode to add three new sales: 5000, 2500 and 1700.
- Read and displayed the updated sales file without overwriting existing records.

## Task 4: Generate Summary Report from File

- Read the sales amounts and converted them into integers.
- Calculated and displayed the total, highest, lowest and average sales.

## Task 5: Create Product Info File

- Collected the names and prices of three products from the user.
- Stored the product names and their prices in `products.txt`.
- Read and displayed the saved product information.

## Task 6: Read File Safely

- Asked the user to enter a filename.
- Used `os.path.exists()` to check whether the path exists before attempting to read the file.
- Displayed the contents of an existing text file or a message if the path was not found.

## Task 7: Export Discounted Prices

- Created a dictionary of five products and their original prices.
- Took a discount percentage from the user and calculated the discounted prices.
- Saved each product's name, original price and discounted price in `discount_report.txt`.
- Reopened the report and displayed its contents.

## How to Run

- Open the assignment folder in VS Code or a terminal with Python 3 installed.
- Run Tasks 1 to 4 in order so that the sales file is created before it is read or updated.
- Run Task 3 only once after Task 1 to avoid duplicate sales records.
- Tasks 5, 6 and 7 require user input.
- No external Python libraries are required.

The programs use three text files: `sales_data.txt`, `products.txt` and `discount_report.txt`.
