# Sales Data Analysis System

A comprehensive sales data analysis application built with Python, featuring data visualization, statistical analysis, and business intelligence capabilities.

## Features

- **Data Management**: Load and validate sales data with integrity checks
- **Business Analysis**: Comprehensive sales analysis with trends and recommendations
- **Product Analytics**: Detailed product performance metrics and comparisons
- **Regional Analysis**: Geographic sales distribution and regional performance
- **Statistical Analysis**: Correlation matrices, distribution analysis, and percentiles
- **Data Visualization**: Interactive charts (trends, performance, distribution)
- **Raw Data Inspection**: Sample data viewing and dataset information

## Architecture

Built using **MVC (Model-View-Controller)** pattern with **SOLID principles**:

- **Models**: Data structures (`SalesData`, `AnalysisResult`)
- **Views**: User interface and presentation layer
- **Controllers**: Business logic coordination
- **Services**: Data operations, analysis, and statistics

## Installation

1. **Clone the repository**
```bash
git clone <repository-url>
cd sales_analysis
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

## Usage

**Run the application:**
```bash
python main.py
```

**Menu Options:**
1. Load and Validate Data
2. Display Dataset Info
3. Comprehensive Analysis
4. Product Analysis
5. Regional Analysis
6. Statistical Analysis
7. View Visualizations
8. View Raw Data
9. Exit

## Dependencies

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing and random data generation
- **matplotlib**: Data visualization and chart generation

## Project Structure

```
sales_analysis/
├── main.py                 # Application entry point
├── controllers/            # Business logic layer
├── models/                 # Data structures
├── services/               # Data operations and analysis
├── views/                  # User interface layer
├── utils/                  # Utility functions
├── plots/                  # Generated visualizations
└── requirements.txt        # Dependencies
```

## Sample Data

The application generates realistic sample sales data including:
- 1000 transaction records
- 5 products across 2 categories
- 4 geographic regions
- Full year 2023 date range
- Randomized quantities and pricing

## Visualizations

All charts are automatically saved as high-quality PNG files in the `plots/` directory:
- **Sales Trends**: Monthly revenue line charts
- **Product Performance**: Revenue comparison bar charts
- **Regional Distribution**: Sales percentage pie charts