import numpy as np
import pandas as pd
from typing import List,Tuple
from sklearn.preprocessing import StandardScaler

import os 
from pathlib import Path

cwd = Path.cwd()
parent = cwd.parent

print(cwd)
print(parent)

dataset_path = parent/"data/customer_data.csv"

df = pd.read_csv(dataset_path)
top5 = df.head()
# print(top5)
df2 = df.drop(columns =["CustomerID"])
# print(df2.head())
missing =df2.isnull().sum().to_dict()
print(missing)


def load_file(file):
    """
    this is the method where we will pass file path to load the data
    """
    try :
        df = pd.read_csv(file)
        return df
    except Exception as e :
        raise FileNotFoundError(f"Error loading dataset from {file}: {e}")


def clean_data(df):
    try:
        attributes = df.head()
        print("THESE ARE THE COLUMNS WE ARE USING ============",attributes)

        # will check any unwanted columns present -- here custid
        df2 = df.drop(columns =["CustomerID"])
        print("====================REMOVED UNWANTED COLUMNS===========================",df2.head())

        # check null values and add mean, median or mode value
        missing =df2.isnull().sum().to_dict()
        print("==================== MISSING VALUES  ===========================",missing)

        cleaned_df = df2.copy()
    
        # Remove duplicate records
        cleaned_df = cleaned_df.drop_duplicates()
        
        # Handle missing values
        num_cols = cleaned_df.select_dtypes(include=[np.number]).columns
        for col in num_cols:
            if cleaned_df[col].isnull().any():
                cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].median())
                


        cat_cols = cleaned_df.select_dtypes(include=["object", "category", "string"]).columns
        for col in cat_cols:
            if cleaned_df[col].isnull().any():
                cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mode()[0])

        return cleaned_df.reset_index(drop=True)
    except Exception as e :
        return "GOT AN ERROR WHILE CLEANING DATA"



def encode_categorical_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Converts categorical columns like 'Gender' to numeric representations.
    
    Returns:
        pd.DataFrame: DataFrame with encoded features.
    """
    encoded_df = df.copy()
    if "Gender" in encoded_df.columns:
        # Binary encoding: Female -> 0, Male -> 1 (or One-Hot for general cases)
        gender_mapping = {"Female": 0, "Male": 1}
        encoded_df["Gender_Code"] = encoded_df["Gender"].map(gender_mapping).fillna(0).astype(int)
    return encoded_df










def scale_features(
    df: pd.DataFrame, 
    feature_cols: List[str]
) -> Tuple[np.ndarray, StandardScaler, pd.DataFrame]:
    """
    Scales numerical features using StandardScaler.
    
    WHY FEATURE SCALING IS ESSENTIAL FOR K-MEANS:
    K-Means is an unsupervised, distance-based clustering algorithm relying on
    Euclidean Distance: d(p, q) = sqrt(sum((p_i - q_i)^2)).
    
    If one feature has a large magnitude/variance (e.g., AnnualIncome spanning
    $20,000 to $140,000), its squared differences will completely overpower features
    with smaller scales (e.g., Age 18-70, SpendingScore 1-100, or MembershipYears 1-10).
    
    StandardScaler standardizes each feature to have a mean of 0 and standard
    deviation of 1 (Z-Score: z = (x - mu) / sigma), ensuring that all attributes
    contribute equally and proportionally to cluster formation.
    
    Args:
        df: Input DataFrame
        feature_cols: List of column names to scale
        
    Returns:
        Tuple:
            - scaled_array (np.ndarray): Scaled numerical matrix
            - scaler (StandardScaler): Fitted scaler instance
            - scaled_df (pd.DataFrame): DataFrame with scaled features
    """
    scaler = StandardScaler()
    scaled_array = scaler.fit_transform(df[feature_cols])
    
    scaled_df = pd.DataFrame(
        scaled_array, 
        columns=[f"{col}_scaled" for col in feature_cols],
        index=df.index
    )
    
    return scaled_array, scaler, scaled_df

