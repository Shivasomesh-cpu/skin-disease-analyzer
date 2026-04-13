import os
import subprocess
import sys

def setup_dataset():
    """
    Automates the download and extraction of the HAM10000 dataset from Kaggle.
    Requires kaggle API credentials (kaggle.json) to be set up.
    """
    dataset_name = "kmader/skin-cancer-mnist-ham10000"
    target_dir = "./ham10000"

    print("--- Skin Disease Dataset Setup ---")
    
    # 1. Check for kaggle CLI
    try:
        import kaggle
    except ImportError:
        print("Kaggle library not found. Installing...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "kaggle"])
    
    # 2. Check for kaggle.json
    kaggle_path = os.path.expanduser("~/.kaggle/kaggle.json")
    if not os.path.exists(kaggle_path):
        print("\n[!] Kaggle API key not found at ~/.kaggle/kaggle.json")
        print("Please follow these steps:")
        print("1. Go to https://www.kaggle.com/settings")
        print("2. Click 'Create New Token'")
        print(f"3. Move the downloaded 'kaggle.json' to: {kaggle_path}")
        return

    # 3. Create target directory
    os.makedirs(target_dir, exist_ok=True)

    # 4. Download and Unzip
    if os.path.exists(os.path.join(target_dir, "HAM10000_metadata.csv")):
        print("\n[✓] Dataset already exists. Skipping download.")
    else:
        print(f"\n[*] Downloading {dataset_name} (~3GB)...")
        try:
            subprocess.run([
                "kaggle", "datasets", "download", "-d", dataset_name,
                "-p", target_dir, "--unzip"
            ], check=True)
            print("\n[✓] Download and extraction complete!")
        except subprocess.CalledProcessError as e:
            print(f"\n[×] Error downloading dataset: {e}")
            print("Make sure you have accepted the dataset rules at: https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000/rules")

if __name__ == "__main__":
    setup_dataset()
