# Project 5 — Customer Behavioural Mining

Internship Big Data Project by Aayush

## What this project does
- Analyses car showroom customer behaviour
- Segments customers into Premium, Mid-Range and Budget categories
- City-wise and brand-wise sales analysis
- Identifies buying patterns using KMeans clustering
- Saves results to CSV file

## Customer Segments
- Premium Customer — High purchase amount, more visits
- Mid-Range Customer — Average purchase amount
- Budget Customer — Low purchase amount, fewer visits

## Files
- `customer_mining.py` — Main Python script
- `dashboard.html` — Visual dashboard
- `data/customers.csv` — Input customer dataset
- `data/customer_output.csv` — Output with segments

## How to run
1. Install libraries: pip3 install pandas scikit-learn
2. Run: python3 customer_mining.py
3. Open dashboard.html in browser

## Tech Stack
- Python 3
- Pandas
- Scikit-learn (KMeans Clustering)
- Chart.js