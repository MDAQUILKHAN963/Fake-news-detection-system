import pandas as pd
import os

isot_path = "data/ISOT_Dataset.csv"
manual_path = "data/WELFake_Dataset.csv"

if os.path.exists(isot_path) and os.path.exists(manual_path):
    print("Loading datasets...")
    df_isot = pd.read_csv(isot_path)
    df_manual = pd.read_csv(manual_path)
    
    print(f"ISOT size: {df_isot.shape}")
    print(f"Manual size: {df_manual.shape}")
    
    # Manual dataset has 'Unnamed: 0' which we don't need, and columns are lowercase vs Title case in ISOT maybe?
    # ISOT from my script: title, text, subject, date, label
    # Manual: Unnamed: 0, title, text, label
    
    # Let's standardize to: title, text, label
    df_isot = df_isot[['title', 'text', 'label']]
    df_manual = df_manual[['title', 'text', 'label']]
    
    # Concatenate
    print("Merging...")
    full_df = pd.concat([df_isot, df_manual], ignore_index=True)
    
    # Shuffle
    full_df = full_df.sample(frac=1).reset_index(drop=True)
    
    print(f"New size: {full_df.shape}")
    full_df.to_csv(isot_path, index=False)
    print("Merged successfully.")
else:
    print("Files not found.")
