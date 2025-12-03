import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import plotly.express as px

def main():
    print("--- Starting Prodigy Task-02: Customer Segmentation Engine ---")

    DATA_PATH = os.path.join('dataset', 'Mall_Customers.csv')
    OUTPUT_DIR = 'output'
    
    if not os.path.exists(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR)

    print(f"[1/5] Loading data from {DATA_PATH}...")
    try:
        df = pd.read_csv(DATA_PATH)
    except FileNotFoundError:
        print(f"Error: File not found at {DATA_PATH}.")
        return

    features = ['Age', 'Annual Income (k$)', 'Spending Score (1-100)']
    X = df[features]

    print("[2/5] Scaling data for K-Means...")
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    k_optimal = 6
    print(f"[3/5] Training K-Means Model (K={k_optimal})...")
    
    kmeans = KMeans(n_clusters=k_optimal, init='k-means++', random_state=42, n_init=10)
    df['Cluster'] = kmeans.fit_predict(X_scaled)

    print("[4/5] Applying Business Labels to Clusters...")
    
    centroids = df.groupby('Cluster')[features].mean()

    def get_cluster_name(row):
        income = row['Annual Income (k$)']
        score = row['Spending Score (1-100)']
        
        if score > 70 and income > 70:
            return "Target: VVIPs (High Inc, High Spend)"
        elif score > 70 and income < 40:
             return "Target: Young Spenders (Low Inc, High Spend)"
        elif score < 40 and income > 70:
            return "Caution: Big Savers (High Inc, Low Spend)"
        elif score < 40 and income < 40:
            return "Risk: Low Potential (Low Inc, Low Spend)"
        elif 40 <= score <= 70:
            return "Standard: Middle Class"
        else:
            return "Review: Moderate Spend/Income"

    centroid_labels = {}
    for cluster_id, row in centroids.iterrows():
        name = get_cluster_name(row)
        centroid_labels[cluster_id] = name

    df['Segment_Name'] = df['Cluster'].map(centroid_labels)
    
    csv_output = os.path.join(OUTPUT_DIR, 'segmented_customers.csv')
    df.to_csv(csv_output, index=False)
    print(f"   -> Data with labels saved to {csv_output}")

    print("[5/5] Generating Interactive 3D Plot...")
    
    fig = px.scatter_3d(
        df, 
        x='Age', 
        y='Annual Income (k$)', 
        z='Spending Score (1-100)',
        color='Segment_Name',
        symbol='Segment_Name',
        hover_data=['Gender', 'Cluster'],
        title='<b>Customer Segmentation 3D</b><br>(Rotate to Explore Demographics)',
        opacity=0.8,
        template='plotly_dark'
    )

    fig.update_layout(
        margin=dict(l=0, r=0, b=0, t=50),
        legend=dict(title="Customer Segments")
    )
    
    html_output = os.path.join(OUTPUT_DIR, '3d_visualization.html')
    fig.write_html(html_output)
    print(f"   -> Interactive Graph saved to {html_output}")
    
    print("   -> Opening graph in browser...")
    fig.show()

    print("\nTask Complete!")

if __name__ == "__main__":
    main()