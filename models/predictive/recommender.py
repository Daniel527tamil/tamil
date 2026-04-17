import pandas as pd

def load_crop_csv(file_path):
    """Loads soil data for the Recommendation model."""
    df = pd.read_csv(file_path)
    print("Dataset Columns:", df.columns.tolist())
    return df