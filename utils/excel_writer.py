
def write_excel(df, path, sheet_name="Sheet1"):
    df.to_excel(path, index=False, sheet_name=sheet_name)
