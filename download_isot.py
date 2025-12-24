import requests
import os
import pandas as pd

urls = {
    "Fake.csv": "https://raw.githubusercontent.com/laxmimerit/fake-real-news-dataset/master/data/Fake.csv",
    "True.csv": "https://raw.githubusercontent.com/laxmimerit/fake-real-news-dataset/master/data/True.csv"
}

if not os.path.exists("data"):
    os.makedirs("data")

def download_and_merge():
    dfs = []
    for filename, url in urls.items():
        print(f"Downloading {filename}...")
        try:
            df = pd.read_csv(url)
            # Add label
            if "Fake" in filename:
                df['label'] = 0
            else:
                df['label'] = 1
            
            dfs.append(df)
            print(f"Downloaded {filename}: {df.shape}")
        except Exception as e:
            print(f"Failed to download {filename}: {e}")
            return False
    
    if len(dfs) == 2:
        print("Merging datasets...")
        full_df = pd.concat(dfs, ignore_index=True)
        # Rename columns to match our pipeline if needed, or just save and let train.py handle
        # Our train.py expects: title, text, label
        # This dataset has: title, text, subject, date
        # So we are good on columns.
        
        output_path = "data/ISOT_Dataset.csv"
        full_df.to_csv(output_path, index=False)
        print(f"Saved merged dataset to {output_path} ({full_df.shape[0]} rows)")
        return True
    return False

if __name__ == "__main__":
    download_and_merge()
