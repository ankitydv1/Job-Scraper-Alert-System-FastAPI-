import pandas as pd

FILE_NAME = "jobs.csv"

def save_jobs(jobs):
    df = pd.DataFrame(jobs)
    df.to_csv(FILE_NAME, index=False)

def load_jobs():
    try:
        return pd.read_csv(FILE_NAME).to_dict("records")
    except:
        return []
