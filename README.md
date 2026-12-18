# Guru99 Bank Automation

Selenium test automation for https://demo.guru99.com/V4/ using Python, Pytest and the Page Object Model.

## Test Cases
- TC-1: Check the login page title
- TC-2: Check the login page buttons and text fields are present
- TC-3: Log in with the credentials from Excel
- TC-4: Check the home page title after login
- TC-5: Check the Manager and New Customer links on the home page

## Project Structure
- `pages/` - page classes (login page, home page)
- `tests/` - test cases
- `utilities/` - code to read data from Excel
- `testdata/TestData.xlsx` - login credentials
- `.env` - URL, browser type and page titles
- `conftest.py` - opens and closes the browser
- `requirements.txt` - list of libraries to install

## How to Run
1. Put your Guru99 User ID in cell B1 and Password in B2 of `testdata/TestData.xlsx`.
2. Install the libraries:

       pip install -r requirements.txt

3. Run the tests:

       pytest

To use Edge instead of Chrome, change `BROWSER_TYPE=chrome` to `BROWSER_TYPE=edge` in `.env`.