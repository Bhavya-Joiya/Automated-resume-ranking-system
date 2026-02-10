import pandas as pd

def rank_resumes(data):
    df = pd.DataFrame(data)
    df.sort_values(by="score", ascending=False, inplace=True)
    df["rank"] = range(1, len(df) + 1)
    return df
