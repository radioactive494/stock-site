import os
import gdown

FILE_ID = "1Jj8QCEZg4tkXKapbYHmOCAZb_Vk0kyaf"
DB_PATH = "nifty_csv_only.db"

if not os.path.exists(DB_PATH):
    print("Downloading database from Google Drive...")
    gdown.download(f"https://drive.google.com/uc?id={FILE_ID}", DB_PATH, quiet=False)
    print("Database downloaded successfully!")
else:
    print("Database already exists, skipping download.")