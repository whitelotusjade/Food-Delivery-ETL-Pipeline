# Food Delivery ETL Pipeline

## Overview

This project demonstrates an end-to-end ETL (Extract, Transform, Load) pipeline built using Python and PostgreSQL.

The pipeline extracts raw food delivery transaction data from a CSV file, cleans and transforms the data into a star schema, and loads analytics-ready fact and dimension tables into PostgreSQL.

## Business Problem

Food delivery companies generate large amounts of transactional data from customers, restaurants, orders, and deliveries.

To support reporting and analytics, this project builds a data pipeline that transforms raw operational data into structured tables that can be used for analyzing:

- Customer behavior
- Restaurant performance
- Order trends
- Delivery performance
- Revenue metrics

## Technologies Used

- Python
- Pandas
- SQLAlchemy
- PostgreSQL
- Git/GitHub

## Project Structure

```
food-delivery-etl/
│
├── ETL/
│   ├── extract.py       # Extracts and cleans raw data
│   ├── transform.py     # Creates fact and dimension tables
│   └── load.py          # Loads tables into PostgreSQL
│
├── data/
│   └── synthetic_food_delivery_transactions.csv
│
├── main.py              # Runs the ETL pipeline
├── requirements.txt     # Python dependencies
├── .gitignore
└── README.md
```

# ETL Pipeline Architecture

```
CSV Source Data
       |
       v
   Extract
       |
       v
Data Cleaning & Validation
       |
       v
  Transform
       |
       v
Star Schema Tables
       |
       v
   Load
       |
       v
PostgreSQL Database
```

# Data Model

The pipeline uses a star schema design consisting of dimension tables and a fact table.

```
                dim_customer
                     |
                     |
dim_restaurant -- fact_orders -- dim_menu
                     |
                     |
                dim_weather
                     |
                dim_discount
```

## Fact Table

### fact_orders

Stores transactional order data and metrics.

Columns include:

- Order ID
- Customer ID
- Restaurant ID
- Menu Item ID
- Pricing information
- Delivery information
- Weather ID

## Dimension Tables

### dim_customer

Stores customer details:

- Customer ID
- Loyalty tier
- Acquisition channel
- Signup date

### dim_restaurant

Stores restaurant information:

- Restaurant ID
- Cuisine
- City
- Rating
- Average preparation time

### dim_menu

Stores menu item details:

- Menu item ID
- Item name
- Category

### dim_discount

Stores discount information:

- Discount code
- Discount type
- Discount value

### dim_weather

Stores weather conditions:

- Temperature
- Precipitation
- Weekend indicator
- Holiday indicator
- Event information

# ETL Process

## Extract

The extraction process:

- Reads raw transaction data from CSV
- Converts timestamp columns into datetime format
- Handles missing discount values
- Removes duplicate records

## Transform

The transformation process:

- Cleans and organizes raw data
- Creates dimension tables
- Creates the fact table
- Generates weather IDs for dimension relationships
- Structures data using a star schema

## Load

The loading process:

- Connects to PostgreSQL using SQLAlchemy
- Creates database tables
- Loads transformed fact and dimension tables

# Data Quality Checks

The pipeline performs basic data validation including:

- Duplicate record removal
- Missing value handling
- Timestamp conversion
- Consistent table structure

# Setup Instructions

## 1. Clone the repository

```bash
git clone https://github.com/yourusername/food-delivery-etl.git
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Configure database connection

Create a `.env` file in the project folder:

```
DATABASE_URL=postgresql://username:password@localhost:5432/food_delivery_pipeline
```

## 4. Run the pipeline

```bash
python main.py
```

# Example Output

```
Starting ETL pipeline...
Extracting data...
Transforming data...
Loading dim_customer...
Loading dim_restaurant...
Loading dim_menu...
Loading dim_discount...
Loading dim_weather...
Loading fact_orders...
ETL pipeline completed successfully.
```
