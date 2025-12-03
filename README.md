# Customer Segmentation Engine (PRODIGY_ML_02)

**An advanced K-Means clustering system that segments retail customers using a 3D demographic approach.**

![Project Banner](images/3d_demo.png)

---

## 🚀 Innovation & Approach
Unlike standard 2D segmentation (which only looks at Income vs. Spending), this project implements a **3D Geometric Clustering** approach incorporating **Age** as a third dimension. This reveals deeper customer behaviors, such as distinguishing between "Young High-Spenders" and "Senior High-Spenders."

### Key Features
1.  **3D Interactive Visualization:** Uses `Plotly` to generate a fully rotatable, zoomable 3D scatter plot instead of static 2D images.
2.  **Business Logic Layer:** Includes a custom interpretation engine that automatically translates cluster centroids into business personas (e.g., *"Target: VVIPs"* instead of just *"Cluster 4"*).
3.  **Automated Pipeline:** A single script handles data loading, scaling, model training, labeling, and visualization.

---

## 🛠️ Tech Stack
* **Python 3.x**
* **Scikit-Learn:** K-Means Clustering Algorithm
* **Plotly:** Interactive 3D Visualization
* **Pandas & NumPy:** Data Manipulation
* **Seaborn/Matplotlib:** Exploratory Data Analysis

---

## 📂 Directory Structure

```text
Prodigy_WD_02_KMeans/
│
├── dataset/
│   └── Mall_Customers.csv          # Input Dataset
│
├── output/                         # Auto-generated results
│   ├── segmented_customers.csv     # Data with assigned clusters & labels
│   └── 3d_visualization.html       # Interactive 3D Graph (Open in Browser)
│
├── Customer_Segmentation.py        # Main execution script
├── requirements.txt                # Dependencies
└── README.md                       # Project Documentation
```
## ⚡ How to Run
1. Clone the repository (or download the folder).
2. Install Dependencies:
    ```bash
    pip install -r requirements.txt
    ```
3. Run the Engine
    ```bash
    python Customer_Segmentation.py
    ```
4. View the Results
- The script will automatically open the Interactive 3D Graph in your default web browser.
- Check the output/ folder for the CSV file with the new cluster labels.

## 📊 Results Interpretation
The system divides customers into 6 distinct groups based on the Elbow Method optimization:

| Segment Name | Characteristics | Strategy |
| :--- | :--- | :--- |
| **Target: VVIPs** | High Income, High Spend | Exclusive offers, Loyalty programs. |
| **Target: Young Spenders** | Low Income, High Spend | Viral marketing, limited-time deals. |
| **Caution: Big Savers** | High Income, Low Spend | Value-proposition ads, bundle deals. |
| **Standard: Middle Class** | Moderate Income, Moderate Spend | Standard retention campaigns. |
| **Risk: Low Potential** | Low Income, Low Spend | Low priority for marketing budget. |

---
## 📜 Dataset
- Source: Kaggle Customer Segmentation Tutorial
- Attributes: CustomerID, Gender, Age, Annual Income (k$), Spending Score (1-100).