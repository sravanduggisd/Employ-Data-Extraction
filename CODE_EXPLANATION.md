# Complete Code Logic and Purpose Explanation

## 🎯 Project Motto / Purpose

This project is an **Employee Data Extraction and Analysis System** that:
1. **Scrapes** employee data from a web table (DataTables example page)
2. **Processes** the raw data to extract meaningful insights
3. **Generates** Excel reports with organized employee information, salary analysis, and work experience calculations

The main goal is to automate the collection, processing, and reporting of employee data from web sources into structured Excel files for business analysis.

---

## 📁 Project Structure

```
INNOBOT_Assignment/
├── main.py                          # Main entry point
├── scraper/
│   ├── __init__.py
│   └── employee_scraper.py          # Web scraping module
├── processing/
│   ├── __init__.py
│   ├── salary_processing.py         # Salary analysis module
│   └── experience_processing.py     # Experience calculation module
├── utils/
│   ├── __init__.py
│   ├── excel_writer.py              # Excel file writer
│   └── logger.py                    # Logging utility
└── Reports/                         # Output folder (generated)
    ├── Employee_data.xlsx
    ├── Salary_Details.xlsx
    └── Work_Experience.xlsx
```

---

## 🔄 Complete Code Logic Flow

### **Step 1: Program Initialization** (`main.py`)

```python
from scraper.employee_scraper import scrape_employee_table
from processing.salary_processing import average_salary_by_position
from processing.experience_processing import calculate_experience
from utils.excel_writer import write_excel
from utils.logger import setup_logger
import os

logger = setup_logger()
logger.info("Program started")
```

**What happens:**
- Imports all necessary modules (scraper, processors, utilities)
- Sets up logging system to track program execution
- Logs the start of the program

**Purpose:** Initialize the application and prepare logging for tracking progress.

---

### **Step 2: Web Scraping** (`scraper/employee_scraper.py`)

```python
def scrape_employee_table():
    response = requests.get(URL)
    soup = BeautifulSoup(response.text, "lxml")
    table = soup.find("table", {"id": "example"})
    headers = [th.text.strip() for th in table.find_all("th")]
    rows = []
    
    for tr in table.find("tbody").find_all("tr"):
        row_data = [td.text.strip() for td in tr.find_all("td")]
        rows.append(row_data)
    
    # Only use headers that match the number of columns in the data
    if rows:
        num_cols = len(rows[0])
        headers = headers[:num_cols] if len(headers) >= num_cols else headers
    
    return pd.DataFrame(rows, columns=headers)
```

**Detailed Logic:**

1. **HTTP Request:**
   - `requests.get(URL)` fetches the HTML page from `https://datatables.net/examples/data_sources/dom.html`
   - This page contains an employee data table

2. **HTML Parsing:**
   - `BeautifulSoup(response.text, "lxml")` parses the HTML content
   - Uses `lxml` parser for fast and efficient parsing

3. **Table Extraction:**
   - `soup.find("table", {"id": "example"})` locates the specific table with ID "example"
   - Extracts all table headers (`<th>` tags) and stores them in a list
   - Extracts all table rows (`<tr>` tags) from the `<tbody>` section

4. **Data Cleaning:**
   - `.text.strip()` removes whitespace from each cell
   - Handles column mismatch (if headers don't match data columns)

5. **DataFrame Creation:**
   - Converts the scraped data into a pandas DataFrame
   - Returns structured data ready for processing

**Output:** A pandas DataFrame with columns like: Name, Position, Office, Age, Start date, Salary

---

### **Step 3: Save Raw Employee Data** (`main.py`)

```python
df = scrape_employee_table()
os.makedirs("Reports", exist_ok=True)
write_excel(df, "Reports/Employee_data.xlsx")
logger.info("Employee data written")
```

**What happens:**
- Calls the scraper function to get employee data
- Creates "Reports" directory if it doesn't exist
- Writes the raw DataFrame to Excel file
- Logs the completion

**Output File:** `Reports/Employee_data.xlsx` - Contains all scraped employee records

---

### **Step 4: Salary Analysis** (`processing/salary_processing.py`)

```python
def average_salary_by_position(df):
    df["Salary"] = df["Salary"].replace('[\$,]', '', regex=True).astype(float)
    return df.groupby("Position")["Salary"].mean().reset_index(name="Average Salary")
```

**Detailed Logic:**

1. **Salary Cleaning:**
   - `replace('[\$,]', '', regex=True)` removes dollar signs ($) and commas (,) from salary strings
   - Example: "$120,000" → "120000"
   - `.astype(float)` converts cleaned strings to numeric values

2. **Grouping and Aggregation:**
   - `groupby("Position")` groups employees by their job position
   - `["Salary"].mean()` calculates the average salary for each position
   - `reset_index(name="Average Salary")` converts the result to a DataFrame with columns: Position, Average Salary

**Example Output:**
| Position | Average Salary |
|----------|----------------|
| Accountant | 85000.0 |
| Software Engineer | 95000.0 |
| Manager | 110000.0 |

**Purpose:** Provides insights into salary distribution across different job positions.

---

### **Step 5: Save Salary Analysis** (`main.py`)

```python
salary_df = average_salary_by_position(df)
write_excel(salary_df, "Reports/Salary_Details.xlsx")
logger.info("Salary details written")
```

**Output File:** `Reports/Salary_Details.xlsx` - Contains average salary by position

---

### **Step 6: Work Experience Calculation** (`processing/experience_processing.py`)

```python
def calculate_experience(df):
    df["Start date"] = df["Start date"].apply(lambda x: datetime.strptime(x, "%Y-%m-%d"))
    today = datetime.today()
    df["Work Experience"] = df["Start date"].apply(lambda d: round((today - d).days / 365, 2))
    df.rename(columns={"Office": "Location"}, inplace=True)
    return df
```

**Detailed Logic:**

1. **Date Parsing:**
   - `datetime.strptime(x, "%Y-%m-%d")` converts date strings (e.g., "2008-11-28") to datetime objects
   - Applied to each "Start date" value using `.apply(lambda x: ...)`

2. **Experience Calculation:**
   - `datetime.today()` gets the current date
   - For each employee: `(today - start_date).days` calculates days between today and start date
   - Divides by 365 to convert days to years
   - `round(..., 2)` rounds to 2 decimal places

3. **Column Renaming:**
   - `rename(columns={"Office": "Location"})` renames "Office" column to "Location" for clarity

**Example Output:**
| Name | Position | Location | Start date | Work Experience |
|------|----------|----------|------------|------------------|
| John Doe | Accountant | Tokyo | 2008-11-28 | 15.23 years |

**Purpose:** Calculates how long each employee has been working at the company.

---

### **Step 7: Save Work Experience Report** (`main.py`)

```python
exp_df = calculate_experience(df)
write_excel(exp_df, "Reports/Work_Experience.xlsx")
logger.info("Work experience written")
```

**Output File:** `Reports/Work_Experience.xlsx` - Contains employee data with calculated work experience

---

### **Step 8: Program Completion** (`main.py`)

```python
logger.info("Program completed successfully")
```

Logs successful completion of all tasks.

---

## 🛠️ Utility Modules Explained

### **Logger Module** (`utils/logger.py`)

```python
def setup_logger():
    logging.basicConfig(
        filename="program.log",
        level=logging.INFO,
        format="%(asctime)s - %(message)s"
    )
    return logging.getLogger()
```

**Purpose:**
- Configures logging to write to `program.log` file
- Logs all INFO level messages with timestamp
- Helps track program execution and debug issues

**Log Format:** `YYYY-MM-DD HH:MM:SS,mmm - Message`

---

### **Excel Writer Module** (`utils/excel_writer.py`)

```python
def write_excel(df, path, sheet_name="Sheet1"):
    df.to_excel(path, index=False, sheet_name=sheet_name)
```

**Purpose:**
- Writes pandas DataFrame to Excel file
- `index=False` excludes row numbers from output
- Uses `openpyxl` library (required dependency) to create .xlsx files

---

## 📊 Data Flow Diagram

```
Web Page (HTML Table)
    ↓
[scrape_employee_table()]
    ↓
Raw DataFrame (Name, Position, Office, Age, Start date, Salary)
    ↓
    ├─→ Save to Employee_data.xlsx
    │
    ├─→ [average_salary_by_position()]
    │   ↓
    │   Salary Analysis DataFrame (Position, Average Salary)
    │   ↓
    │   Save to Salary_Details.xlsx
    │
    └─→ [calculate_experience()]
        ↓
        Experience DataFrame (with Work Experience column)
        ↓
        Save to Work_Experience.xlsx
```

---

## 📋 Summary of Output Files

1. **Employee_data.xlsx**
   - Raw scraped data
   - All original columns from the web table
   - Complete employee records

2. **Salary_Details.xlsx**
   - Aggregated salary data
   - Average salary per job position
   - Useful for compensation analysis

3. **Work_Experience.xlsx**
   - Employee data with calculated work experience
   - "Office" renamed to "Location"
   - Shows years of service for each employee

---

## 🔑 Key Concepts Used

1. **Web Scraping:** Extracting data from HTML tables using BeautifulSoup
2. **Data Processing:** Cleaning and transforming data with pandas
3. **Data Aggregation:** Grouping and calculating statistics (mean salary)
4. **Date Calculations:** Computing time differences for experience
5. **File I/O:** Writing structured data to Excel files
6. **Logging:** Tracking program execution for debugging

---

## 💡 Use Cases

This system can be used for:
- **HR Analytics:** Understanding salary distributions and employee tenure
- **Data Migration:** Moving employee data from web sources to Excel
- **Reporting Automation:** Generating regular reports without manual work
- **Business Intelligence:** Analyzing workforce composition and compensation

---

## 🚀 Execution Flow Summary

1. **Start** → Initialize logger
2. **Scrape** → Get employee data from web
3. **Save Raw** → Export original data to Excel
4. **Process Salary** → Calculate average salary by position
5. **Save Salary** → Export salary analysis to Excel
6. **Process Experience** → Calculate work experience for each employee
7. **Save Experience** → Export experience data to Excel
8. **Complete** → Log successful completion

---

This code demonstrates a complete **ETL (Extract, Transform, Load)** pipeline:
- **Extract:** Web scraping
- **Transform:** Data cleaning and calculations
- **Load:** Excel file generation

