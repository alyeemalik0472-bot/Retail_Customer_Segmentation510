# 🛍️ Retail Customer Segmentation Analysis

![Python](https://img.shields.io/badge/Python-3.13-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Status](https://img.shields.io/badge/Status-Complete-success)

A comprehensive machine learning project for customer segmentation using advanced clustering algorithms and dimensionality reduction techniques.

## 📊 Project Overview

This project implements an end-to-end customer segmentation analysis on retail transaction data to identify distinct customer groups and enable data-driven marketing strategies. The analysis uses multiple clustering algorithms and visualization techniques to provide actionable business insights.

**Dataset**: 3,900 customer records with 18 features including demographics, transaction metrics, and behavioral data.

## 🎯 Key Features

- **Multiple Clustering Algorithms**: KMeans and HDBSCAN for robust segmentation
- **Dimensionality Reduction**: UMAP and PCA for 2D visualization
- **Comprehensive EDA**: 20+ professional visualizations including heatmaps, boxplots, and distribution plots
- **Business Intelligence**: Automated segment interpretation with actionable recommendations
- **Product & Behavior Analysis**: Deep dive into customer preferences and patterns
- **Export Functionality**: Save segmented data for downstream applications

## 🚀 Technologies Used

- **Python 3.13**
- **Data Processing**: pandas, numpy
- **Visualization**: matplotlib, seaborn
- **Machine Learning**: scikit-learn, hdbscan, umap-learn
- **Development**: Jupyter Notebook, uv package manager

## 📁 Project Structure

```
Retail_Customer_segmenation/
├── Retail_segmenation.ipynb       # Main analysis notebook
├── customer_transactions_final.csv # Dataset
├── explore_data.py                 # Data exploration script
├── pyproject.toml                  # Project dependencies
├── uv.lock                         # Dependency lock file
└── README.md                       # Project documentation
```

## 🔧 Installation

1. **Clone the repository**
```bash
git clone https://github.com/alyeemalik0472-bot/Retail_Customer_Segmentation510.git
cd Retail_Customer_Segmentation510
```

2. **Install dependencies** (using uv)
```bash
uv sync
```

Or using pip:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn hdbscan umap-learn jupyter
```

3. **Launch Jupyter Notebook**
```bash
jupyter notebook Retail_segmenation.ipynb
```

## 📖 Analysis Workflow

### 1. Data Preprocessing
- Load and explore customer transaction data
- Handle missing values and data quality issues
- Perform statistical analysis

### 2. Exploratory Data Analysis (EDA)
- Categorical variable distributions
- Correlation heatmaps
- Boxplots by customer segments
- Outlier identification

### 3. Feature Engineering
- Select relevant features for clustering
- Standardize numerical features (StandardScaler)
- Prepare feature matrix for modeling

### 4. Customer Segmentation - KMeans
- Elbow method for optimal K selection
- Silhouette score analysis (K=2 to 10)
- Cluster assignment and quality metrics
- Silhouette plot visualization

### 5. Customer Segmentation - HDBSCAN
- Density-based clustering with noise detection
- Parameter tuning (min_cluster_size, min_samples)
- Comparison with KMeans results

### 6. Dimensionality Reduction
- **UMAP**: 2D projection for visual analysis
- **PCA**: Alternative dimensionality reduction
- Dual visualizations (KMeans vs HDBSCAN)

### 7. Cluster Profiling
- Statistical profiles for each segment
- Normalized heatmaps of cluster centroids
- Boxplot comparisons across key metrics
- Business interpretation of segments

### 8. Product Segmentation
- Product category preferences by cluster
- Heatmap of product affinity
- Top 3 products per segment

### 9. Behavior Analysis
- RFM analysis (Recency, Frequency, Monetary)
- Payment method preferences
- Discount usage patterns
- Temporal purchasing trends

### 10. Business Insights & Recommendations
- Automated segment classification:
  - 🌟 **Strategic** (High-Value)
  - 💎 **Leverage** (High-Spend, Moderate Frequency)
  - ⚡ **Engaged** (High-Frequency, Moderate Spend)
  - 📊 **Non-Critical** (Lower Priority)
- Actionable recommendations per segment
- KPI linkage and validation framework

## 📊 Sample Visualizations

The notebook generates 20+ professional visualizations including:
- Correlation heatmaps
- Cluster distribution plots (bar charts, pie charts)
- Silhouette plots
- UMAP/PCA scatter plots
- Boxplot comparisons
- Product preference heatmaps
- Behavioral pattern charts

## 💾 Output Files

Running the full analysis generates:
- `customer_segments_results.csv` - Full dataset with cluster assignments
- `cluster_profiles.csv` - Mean values per segment for reporting

## 🎯 Business Value

### Strategic Applications
- **Targeted Marketing**: Customize campaigns for specific customer segments
- **Customer Retention**: Identify high-value customers for VIP programs
- **Product Recommendations**: Personalize offerings based on segment preferences
- **Resource Allocation**: Optimize marketing spend by segment priority
- **Churn Prevention**: Early identification of at-risk segments

### Sample Recommendations
- **High-Value Segments**: VIP programs, dedicated account managers, exclusive access
- **Moderate-Value Segments**: Upsell campaigns, tier upgrades, bundle offers
- **Low-Spend Segments**: Re-engagement campaigns, win-back offers, automation

## 📈 Results

- **Clustering Quality**: Silhouette score analysis ensures well-separated segments
- **Model Comparison**: KMeans vs HDBSCAN for robustness
- **Visualization**: Clear cluster separation in UMAP/PCA projections
- **Actionable Insights**: Specific recommendations for each customer segment

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

## 👤 Author

**Alyee Malik**
- GitHub: [@alyeemalik0472-bot](https://github.com/alyeemalik0472-bot)

## 🙏 Acknowledgments

- Dataset: Retail customer transaction data
- Libraries: scikit-learn, HDBSCAN, UMAP, pandas, matplotlib, seaborn

---

**⭐ If you find this project helpful, please give it a star!**
