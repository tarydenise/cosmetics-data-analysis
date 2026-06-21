# Overview

For this project, I wanted to practice working with a real dataset and using Python and Pandas to clean, explore, and answer a few questions. I used a cosmetics dataset from Kaggle that includes product names, brands, categories, prices (in INR), ratings, and more.

My main goals were to understand which brands are rated the highest, which brands tend to be the most expensive, and which products offer the best value for their price.

Dataset: https://www.kaggle.com/datasets/devi5723/e-commerce-cosmetics-dataset?resource=download

[Software Demo Video](https://youtu.be/B5NPP4h6rcQ)

# Data Analysis Results

Below are the three questions I analyzed and the results I found:

### **1. Which brands have the highest average product rating?**

After cleaning the data and keeping only brands with at least 5 products, the top brands averaged around 4.7-5.0 stars. Brands like Gush, Urban Veda, Dr Teal's, and Nutriment ranked the highest.

### **2. Which brands have the highest average price (INR)?**

Luxury brands like TOM FORD, Make Up For Ever, Viktor&Rolf, and CHANEL had the highest average prices in the dataset.

### **3. Which products offer the best value in each subcategory?**

To measure "value", I created a simple score:

**value_score = rating / price**

This highlights products that are highly rated *and* inexpensive.

I then pulled the **Top 3 best-value products per subcategory**, which gave anice breakdown of affordable, well-rated items across categories like lip balm, face oil, primer, etc.

# Development Environment

- Python 3
- Pands
- VS Code

# Useful Websites

- https://pands.pydata.org/docs/
- https://stackoverflow.com/
- https://www.kaggle.com/

# Future Work

- Add visualizations (bar charts, scatter plots, etc.)
- Explore trends by retailer or brand size
- Build a small dashboard to displaythe results interactively
