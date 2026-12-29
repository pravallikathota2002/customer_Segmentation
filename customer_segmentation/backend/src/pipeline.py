from pathlib import Path
import joblib
from sklearn.metrics import silhouette_score

from data_preprocessing import load_file, clean_data, encode_categorical_features, scale_features
from clustering import elbow_method, train_kmeans

BASE = Path(__file__).resolve().parent
DATA_PATH = BASE.parent / "data" / "customer_data.csv"
MODEL_PATH = BASE.parent / "models" / "segmentation_model.joblib"

FEATURES = [
    "Age",
    "AnnualIncome",
    "SpendingScore",
    "PurchaseFrequency",
    "AveragePurchaseValue",
]


def customer_segmentation(file, k=5):
    # 1. Load, clean and encode
    data = load_file(file)
    cleaned = clean_data(data)
    encoded = encode_categorical_features(cleaned)

    # 2. Scale
    scaled_array, scaler, _ = scale_features(encoded, FEATURES)

    # 3. Check K
    inertias = elbow_method(scaled_array)
    for n, inertia in inertias.items():
        print(f"K={n}  inertia={inertia:.1f}")

    # 4. Train and evaluate
    model, labels = train_kmeans(scaled_array, k)
    print("Silhouette score:", round(silhouette_score(scaled_array, labels), 3))

    # 5. Summarise the segments
    result = encoded.assign(Segment=labels)
    print(result.groupby("Segment")[FEATURES].mean().round(1))
    print(result["Segment"].value_counts().sort_index())

    # 6. Save
    joblib.dump({"model": model, "scaler": scaler, "features": FEATURES}, MODEL_PATH)
    print("Model saved to", MODEL_PATH)

    return result


if __name__ == "__main__":
    result = customer_segmentation(DATA_PATH)
    result.to_csv(BASE / "customer_segments.csv", index=False)