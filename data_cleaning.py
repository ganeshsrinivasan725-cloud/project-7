import pandas as pd

def save_to_csv(data, filename="output/data.csv"):
    df = pd.DataFrame(data)
    df.to_csv(filename, index=False)
    print("Data saved successfully!")