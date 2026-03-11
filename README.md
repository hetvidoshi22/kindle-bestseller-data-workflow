# Kindle Bestseller Data Workflow

An AI-assisted workflow for extracting and structuring data from the Amazon Kindle Bestseller page for the **Paranormal Romance** category. The project demonstrates a simple end-to-end pipeline that collects data from a bestseller list and individual book pages, cleans the data, and produces a structured dataset for analysis.

## Objective

The goal of this project is to build a workflow that:

1. Extracts book metadata from a Kindle bestseller list.
2. Visits each individual book page to collect additional details.
3. Cleans and structures the data into a usable dataset.

This type of workflow can be useful for **market analysis, recommendation systems, or exploratory data analysis**.

## Workflow

The data extraction pipeline consists of three stages:

### 1. Extract Bestseller Page Data
The Kindle bestseller page is parsed to collect:
- Rank
- Book Title
- Author
- Rating
- Number of Reviews
- Price
- Book URL

### 2. Visit Individual Book Pages
Each book URL is visited programmatically to extract additional metadata:
- Description
- Publisher
- Publication Date

### 3. Data Cleaning & Structuring
The collected data is cleaned and standardized:
- Ratings converted to numeric format
- Review counts converted to integers
- Prices standardized as numeric values
- Publication dates converted to datetime format
- Missing values handled safely

The final dataset is exported as a CSV file.

## Output Dataset

The dataset contains the following fields:

Rank  
Title  
Author  
Rating  
Reviews  
Price  
URL  
Description  
Publisher  
Publication_Date  

## Technologies Used

- Python
- Requests
- BeautifulSoup
- Pandas

## Possible Analysis

The dataset can be used for:
- Price distribution analysis
- Review count vs ranking trends
- Publisher concentration analysis
- Popularity insights in the paranormal romance category

## Notes

- Missing fields are left blank rather than inferred.
- Requests are throttled with a short delay to avoid sending rapid requests.
