#pip install --trusted-host=pypi.org --trusted-host=files.pythonhosted.org pytest-playwright 
import re
from playwright.sync_api import Page, expect, sync_playwright,Playwright
import pyodbc
import pandas as pd

cnxn = pyodbc.connect("Driver={ODBC Driver 17 for SQL Server};"
                        "Server=ServerName;"
                        "Database=DBName;"
                        "uid=Userid;pwd=Password")
df = pd.read_sql_query('select top(10)* from evaluation', cnxn)

cur = cnxn.cursor()
cur.execute("""
load data here form DB
""")
results = cur.fetchall()
results_as_list = [i[0] for i in results]
countEval = str(results_as_list[0])

# evalcount = pd.read_sql_query("""select count(distinct e.evaluation_id) from evaluation e 
# inner join standard_results sr
# on e.evaluation_id = sr.evaluation_id
# where e.firm_id = '114.4'
# and e.evaluation_status = 'Published'""", cnxn)
# list(evalcount)
# print(evalcount[len(evalcount)-1])
# count = str(evalcount).strip()
# print(evalcount)
# print(count[3]+count[4])
# print(type(count))

    
with sync_playwright() as playwright:
    firefox = playwright.chromium
    browser = firefox.launch(headless=False)
    page = browser.new_page()
    targetID = 'b0be5c9d-8c9f-4db9-a5e7-f2750e294d1c'
    filter2024 = 'body > div.MuiPopover-root.listbox-popover.MuiModal-root.css-jp7szo > div.MuiPaper-root.MuiPaper-elevation.MuiPaper-rounded.MuiPaper-elevation8.MuiPopover-paper.css-1dmzujt > div > div > div.MuiGrid-root.MuiGrid-container.MuiGrid-item.MuiGrid-direction-xs-column.css-1kpyw3c > div.MuiGrid-root.MuiGrid-item.MuiGrid-grid-xs-true.ListBoxInline-listboxWrapper.css-1pbssk3 > div:nth-child(2) > div > div.ListBox-styledScrollbars.css-1nwu5vb > div > div:nth-child(1) > div > div.MuiGrid-root.MuiGrid-item.RowColumn-cell.css-bb28t2'
    mentainenceStandardsKPI = '100.0%'
    page.goto("https://stage-analytics.trueview.ecosure.com/internal_forms_authentication/?targetId="+targetID)
    page.locator("#username-input").fill("GLOBAL\PRASADH")
    page.locator("#password-input").fill("DhrmPAPE1997")
    page.locator("#loginbtn").click()

    page.goto('https://stage-analytics.trueview.ecosure.com/sense/app/7b1bc3ba-9a82-4c18-a1de-4219d40c17bf/sheet/nedm/state/analysis')
    page.wait_for_timeout(30000)
    page.pause()
    evaluationCount = page.locator("#jpHWddj_content > div > div > div > div:nth-child(3) > font:nth-child(1)")
    expect(evaluationCount).to_contain_text('20')
    page.pause()
    #browser.close()