# elbow method and silhouete method for getting correct k value
import numpy as np
from sklearn.cluster import KMeans
from typing import Tuple


def elbow_method(scaled_data:np.ndarray,k_range: range = range(2, 11),random_state: int = 42): 
    """
    this the method where we pass scaled array, random state and number of clusters to the algorithm 
    will get the optimum value for k. will graph the values and check where it will decrease more in initail steps 
    but after some time for one unit reduction is very less that is the optimum point
    """

    # k-means++ =========== where initially it will take one random point as centroid, and next random points
    #  are taken farthest from first random point, instead of taking closest points
    inertias = {}
    for k in k_range:
        kmeans = KMeans(n_clusters=k, init="k-means++", n_init=10, random_state=random_state)
        kmeans.fit(scaled_data)
        inertias[k] = float(kmeans.inertia_)
    return inertias



def train_kmeans(
    scaled_data: np.ndarray, 
    n_clusters: int, 
    random_state: int = 42
) -> Tuple[KMeans, np.ndarray]:
    """
    Trains a K-Means model with k-means++ initialization on scaled data.
    
    Args:
        scaled_data: Standardized feature matrix.
        n_clusters: Number of clusters (K).
        random_state: Reproducibility seed.
        
    Returns:
        Tuple:
            - kmeans (KMeans): Fitted scikit-learn model
            - labels (np.ndarray): Cluster assignments (0 to K-1)
    """
    kmeans = KMeans(
        n_clusters=n_clusters, 
        init="k-means++", 
        n_init=10, 
        max_iter=300, 
        random_state=random_state
    )
    labels = kmeans.fit_predict(scaled_data)
    return kmeans, labels