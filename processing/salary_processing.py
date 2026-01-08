
def average_salary_by_position(df):
    df["Salary"] = df["Salary"].replace('[\$,]', '', regex=True).astype(float)
    return df.groupby("Position")["Salary"].mean().reset_index(name="Average Salary")
