# QlikAutomationTesting
This Python script connects to SQL Server (pyodbc, Pandas) to fetch data, then launches a Playwright Chromium browser. It navigates to a URL with a 5-second delay and uses page.pause() to open the Playwright Inspector for debugging before closing the browser.
# Project Title: SQL Server Data Retrieval and Playwright Web Automation Demo

This project demonstrates a combination of technologies to connect to a SQL Server database, retrieve data using Python/Pandas, and then initiate a web automation session using Playwright.

## Prerequisites

Before running the script, ensure you have the following installed:

1.  **Python 3.x**
2.  **Microsoft ODBC Driver 17 for SQL Server:** This driver is necessary for the `pyodbc` library to connect to the SQL Server database.
3.  **Access to the SQL Server:** The script requires Windows Authentication and access permissions to the server `AMECSTVQSQUE01D` and the database `TrueViewQPowerDev`.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone [repository-url]
    cd [repository-name]
    ```

2.  **Install Python dependencies:**
    ```bash
    pip install pyodbc pandas playwright
    ```

3.  **Install Playwright browser drivers:**
    ```bash
    playwright install
    ```
    *(Note: The script is configured to use the Chromium browser.)*

## Usage

Run the main Python script:

```bash
python your_script_name.py
