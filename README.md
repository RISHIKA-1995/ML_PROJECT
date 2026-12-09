# 🎧 Bluetooth Headphone Price Predictor

An end-to-end Machine Learning project that predicts a suitable selling price for new wireless Bluetooth headphones in the Indian market based on product specifications and competitive market analysis using Amazon product listings.

## 📌 Problem Statement

Your company is planning to release a new wireless Bluetooth headphone in the Indian market. The data science team is asked to recommend a suitable selling price based on the technical specifications of the new headphone and the market demand for similar products by analyzing data collected from Amazon, one of the world's largest e-commerce platforms.

The objective is to develop a Machine Learning model that analyzes headphone specifications and predicts an estimated market price.

## 🎯 Project Objectives

- Collect Bluetooth headphone product information from Amazon.
- Enhance the collected dataset using prompt engineering.
- Analyze product pricing, brands, specifications and market indicators.
- Identify important features influencing headphone prices.
- Train and compare multiple Machine Learning regression models.
- Select and optimize the best-performing model.
- Deploy the trained model using Flask.
- Make the application accessible through Ngrok.

## 🔄 Project Workflow

The project follows these stages:

1. Web Scraping
2. Dataset Enhancement using Prompt Engineering
3. Data Validation
4. Exploratory Data Analysis (EDA)
5. Feature Engineering
6. Feature Selection
7. Data Preprocessing
8. Machine Learning Model Training
9. Model Comparison
10. Hyperparameter Tuning
11. Model Evaluation
12. Feature Importance Analysis
13. Flask Application Development
14. Ngrok Deployment

## 📊 1. Data Collection

Product information was collected from Amazon India using Python-based web scraping.

The collected dataset contains 300 product records.

The original scraped attributes include:

- Product Name
- Brand
- Price
- Discount
- Rating
- Review Count
- Sensitivity
- Color
- Weight
- Form Factor
- Water Resistance Level
- Battery Life
- Noise Control
- Connectivity
- Product URL

## 🤖 2. Dataset Enhancement

Prompt engineering was used to enrich and structure the scraped dataset.

Additional features include:

- Normalized Brand
- Price in INR
- Discount Percentage
- Estimated MRP
- Savings
- Cleaned Review Count
- Battery Life in Hours
- Weight in Grams
- Driver Size
- Bluetooth Version
- Low Latency
- IP Rating
- Price Tier
- Weighted Rating Score

The enhanced dataset contains 300 records and 32 columns.

Enhanced information was checked during the data validation stage. Extracted technical specifications were reviewed for consistency before selecting model inputs.

## 📈 3. Exploratory Data Analysis (EDA)

EDA was performed to understand the collected Bluetooth headphone market.

Visualizations include:

- Headphone Price Distribution
- Top 10 Brands
- Price Comparison by Brand
- Price Distribution by Form Factor
- Price vs Customer Rating
- Price Segment Distribution
- Numerical Feature Correlation Heatmap

The analysis helps identify pricing patterns and understand the distribution of products across different market segments.

Customer ratings and review counts are used as market-analysis indicators, not as inputs to the new-product prediction model.

## 🛠️ 4. Feature Engineering and Selection

Additional features were created to represent headphone capabilities.

Engineered features:

- has_anc
- has_enc
- has_sound_isolation

### Selected Model Features

| Feature | Description |
|---|---|
| brand_normalized | Normalized headphone brand |
| Form Factor | Type of headphone |
| Connectivity | Connectivity specification |
| ip_rating | Water resistance rating |
| driver_size_mm | Driver size |
| bluetooth_version | Bluetooth version |
| low_latency_ms | Audio latency |
| has_anc | Active Noise Cancellation availability |
| has_enc | Environmental Noise Cancellation availability |
| has_sound_isolation | Sound isolation availability |

### Target Variable

`price_inr`

Columns derived from price and post-purchase information were excluded to prevent data leakage.

Battery life and weight were temporarily excluded from the baseline model because some extracted values required further verification.

## 🧠 5. Machine Learning Algorithms

Seven regression algorithms were trained and compared:

1. Linear Regression
2. Ridge Regression
3. Decision Tree Regressor
4. Random Forest Regressor
5. Extra Trees Regressor
6. Gradient Boosting Regressor
7. AdaBoost Regressor

### Model Comparison

The following results were obtained during five-fold grouped cross-validation:

| Model | MAE | RMSE | R² Score |
|---|---:|---:|---:|
| Extra Trees | 479.09 | 1162.97 | 0.8745 |
| Decision Tree | 482.32 | 1145.00 | 0.8800 |
| Random Forest | 502.05 | 1143.57 | 0.8862 |
| Gradient Boosting | 515.96 | 1119.03 | 0.8856 |
| AdaBoost | 966.08 | 1483.38 | 0.7728 |
| Ridge Regression | 1166.56 | 1954.45 | 0.6842 |
| Linear Regression | 1225.78 | 2013.32 | 0.6569 |

Extra Trees, Decision Tree, Random Forest and Gradient Boosting were selected for further hyperparameter tuning.

Extra Trees was selected based on its lowest tuned cross-validation MAE.

## 📊 6. Final Model Evaluation

The selected Extra Trees model was evaluated on a separate test dataset.

| Metric | Result |
|---|---:|
| Best Model | Extra Trees Regressor |
| MAE | ₹338.34 |
| RMSE | ₹743.44 |
| R² Score | 0.6921 |

### Understanding the Evaluation

**Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted prices.

**Root Mean Squared Error (RMSE):** Gives greater weight to larger prediction errors.

**R² Score:** Measures the proportion of price variation explained by the model.

The R² score of 0.6921 indicates that the model explains approximately 69.21% of the price variation in the test dataset. It is not a classification accuracy percentage.

## 🚀 7. Application Deployment

The trained model is integrated into a Flask web application.

### Backend
- Python
- Flask
- Pandas
- NumPy
- Scikit-learn
- Joblib

### Frontend
- HTML
- CSS

### Application Features

Users can enter headphone specifications through a web interface:

- Brand
- Form Factor
- Connectivity
- Water Resistance Rating
- Driver Size
- Bluetooth Version
- Low Latency
- Active Noise Cancellation
- Environmental Noise Cancellation
- Sound Isolation

After submitting the specifications, the application passes the inputs to the trained Machine Learning model and displays the estimated headphone price.

### Ngrok Integration

Ngrok is used to expose the locally running Flask application through a public URL for external testing and demonstration.

## 🏗️ Project Architecture

```text
Amazon Product Listings
          |
          v
     Web Scraping
          |
          v
  Dataset Enhancement
   (Prompt Engineering)
          |
          v
    Data Validation
          |
          v
          EDA
          |
          v
   Feature Engineering
          |
          v
    Feature Selection
          |
          v
   Data Preprocessing
          |
          v
   Seven ML Algorithms
          |
          v
    Model Comparison
          |
          v
 Hyperparameter Tuning
          |
          v
    Extra Trees Model
          |
          v
       Model.pkl
          |
          v
    Flask Application
          |
          v
       HTML + CSS
          |
          v
        Ngrok
          |
          v
      Public URL
```

## 📁 Project Structure

```text
Bluetooth-Headphone-Price-Predictor/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_Data_Validation.ipynb
│   ├── 02_EDA.ipynb
│   ├── 03_Feature_Engineering.ipynb
│   └── 04_Model_Training.ipynb
│
├── models/
│   └── headphone_price_model.pkl
│
├── reports/
│   ├── figures/
│   ├── model_comparison.csv
│   └── hyperparameter_tuning_results.csv
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── app.py
├── scraping.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ 8. Installation and Execution

### Prerequisites

- Python
- VS Code
- Git
- Ngrok (for public access)

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

### Step 2: Navigate to the Project

```bash
cd Bluetooth-Headphone-Price-Predictor
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Run the Flask Application

```bash
python app.py
```

### Step 7: Open the Application

Visit:

```text
http://127.0.0.1:5000
```

### Step 8: Run Using Ngrok

After configuring your Ngrok authentication token:

```bash
ngrok http 5000
```

Ngrok generates a public URL that can be used to access the application while the local Flask server and tunnel are running.

## 🔮 9. Future Scope

- Increase the dataset size with more verified headphone listings.
- Improve the reliability of extracted technical specifications.
- Incorporate more robust market-demand indicators.
- Experiment with advanced regression and ensemble models.
- Improve prediction performance across budget and premium segments.
- Add price-range recommendations.
- Deploy the application on a permanent cloud hosting platform.

## 👩‍💻 Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Data Collection | Web Scraping |
| Data Manipulation | Pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Machine Learning | Scikit-learn |
| Model Persistence | Joblib |
| Backend | Flask |
| Frontend | HTML, CSS |
| Tunneling | Ngrok |
| Development Environment | VS Code, Jupyter Notebook |
| Version Control | Git, GitHub |

## 📌 Conclusion

The Bluetooth Headphone Price Predictor demonstrates an end-to-end Machine Learning workflow, beginning with Amazon product data collection and dataset enhancement, followed by exploratory analysis, feature engineering, regression model comparison and evaluation.

The selected Extra Trees model is integrated with a Flask application to provide estimated headphone prices based on user-entered specifications.

The project demonstrates how Machine Learning can support product pricing decisions through technical specification analysis and competitive market research.
