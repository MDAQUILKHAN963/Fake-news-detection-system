import requests
import os
import time

urls = [
    # GitHub Raw/LFS links
    "https://github.com/d-anshul/Fake-News-Detector/raw/main/WELFake/WELFake_Dataset.csv",
    "https://github.com/d-anshul/Fake-News-Detector/raw/master/WELFake/WELFake_Dataset.csv",
    "https://raw.githubusercontent.com/d-anshul/Fake-News-Detector/main/WELFake/WELFake_Dataset.csv",
    "https://raw.githubusercontent.com/d-anshul/Fake-News-Detector/master/WELFake/WELFake_Dataset.csv",
    "https://raw.githubusercontent.com/d-anshul/Fake-News-Detector/main/WELFake_Dataset.csv",
    "https://zenodo.org/record/4561253/files/WELFake_Dataset.csv?download=1"
]
output_path = "data/WELFake_Dataset.csv"

if not os.path.exists("data"):
    os.makedirs("data")

def download_file():
    for url in urls:
        print(f"Trying to download from {url}...")
        try:
            response = requests.get(url, stream=True, timeout=60)
            
            if response.status_code == 404:
                print("File not found (404).")
                continue
            
            if response.status_code == 429:
                print("Rate limited (429).")
                continue
                
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            
            # Check for LFS pointer (usually small text file)
            # If it's small, we can read the first chunk to check content
            is_lfs_pointer = False
            first_chunk = next(response.iter_content(chunk_size=1024), b'')
            
            if b'version https://git-lfs.github.com/spec/v1' in first_chunk:
                print("Detected LFS pointer. Skipping raw link, trying 'github.com/.../raw/...' format which handles redirects.")
                # The first two URLs in list are 'raw' redirects, so if this was one of them, it failed to redirect?
                # Actually, requests follows redirects by default.
                continue

            # If valid, write first chunk and rest
            if total_size > 0 and total_size < 2000 and not is_lfs_pointer:
                 print(f"File quite normally small ({total_size} bytes). Proceeding cautiously.")

            block_size = 1024 * 1024 # 1 MB
            wrote = len(first_chunk)
            
            with open(output_path, 'wb') as f:
                f.write(first_chunk)
                for chunk in response.iter_content(chunk_size=block_size):
                    wrote += len(chunk)
                    f.write(chunk)
                    if total_size > 0:
                        percent = wrote / total_size * 100
                        print(f"Downloaded {percent:.1f}% ({wrote//(1024*1024)} MB)", end='\r')
            
            if wrote < 1000:
                 print(f"\nWarning: Downloaded file is very small ({wrote} bytes). content: {first_chunk}")
                 # You might want to remove it or keep it?
            
            print(f"\nDataset saved to {output_path}")
            return True
            
        except Exception as e:
            print(f"Error: {e}")
            
    return False

if __name__ == "__main__":
    if download_file():
        print("Download successful.")
    else:
        print("All download attempts failed.")
        exit(1)
