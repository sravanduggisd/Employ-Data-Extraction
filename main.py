
from scraper.employee_scraper import scrape_employee_table
from processing.salary_processing import average_salary_by_position
from processing.experience_processing import calculate_experience
from utils.excel_writer import write_excel
from utils.logger import setup_logger
import os

logger = setup_logger()
logger.info("Program started")

df = scrape_employee_table()
os.makedirs("Reports", exist_ok=True)
write_excel(df, "Reports/Employee_data.xlsx")
logger.info("Employee data written")

salary_df = average_salary_by_position(df)
write_excel(salary_df, "Reports/Salary_Details.xlsx")
logger.info("Salary details written")

exp_df = calculate_experience(df)
write_excel(exp_df, "Reports/Work_Experience.xlsx")
logger.info("Work experience written")

logger.info("Program completed successfully")
