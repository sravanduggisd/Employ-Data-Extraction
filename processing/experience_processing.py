
from datetime import datetime

def calculate_experience(df):
    df["Start date"] = df["Start date"].apply(lambda x: datetime.strptime(x, "%Y-%m-%d"))
    today = datetime.today()
    df["Work Experience"] = df["Start date"].apply(lambda d: round((today - d).days / 365, 2))
    df.rename(columns={"Office": "Location"}, inplace=True)
    return df
