# Statistical Service - Advanced Mathematical Analysis
# This service provides statistical analysis capabilities including
# correlation analysis, distribution analysis, and descriptive statistics

import pandas as pd
from typing import Dict, Any


class StatisticalService:
    """Service class for performing statistical analysis on sales data
    
    This service provides advanced mathematical analysis capabilities:
    - Correlation analysis between variables
    - Distribution analysis and descriptive statistics
    - Percentile calculations for data distribution understanding
    - Statistical measures for data quality assessment
    
    Used to provide deeper insights into data patterns and relationships
    that support business decision making.
    """

    def calculate_correlation(self, data: pd.DataFrame) -> pd.DataFrame:
        """Calculate correlation matrix between numerical variables
        
        Args:
            data: Sales DataFrame containing numerical columns
            
        Returns:
            pd.DataFrame: Correlation matrix showing relationships between variables
            
        The correlation matrix helps identify:
        - Relationships between quantity, price, and total sales
        - Potential multicollinearity issues
        - Variables that move together or in opposite directions
        
        Correlation values range from -1 to 1:
        - 1: Perfect positive correlation
        - 0: No correlation
        - -1: Perfect negative correlation
        """
        # Select only numerical columns for correlation analysis
        numerical_data = data[['quantity', 'unit_price', 'total_sales']]
        
        # Calculate Pearson correlation coefficient matrix
        return numerical_data.corr()

    def sales_distribution(self, data: pd.DataFrame) -> Dict[str, Any]:
        """Analyze the statistical distribution of sales amounts
        
        Args:
            data: Sales DataFrame containing total_sales column
            
        Returns:
            Dict containing distribution statistics:
            - mean: Average sales amount
            - median: Middle value (50th percentile)
            - std: Standard deviation (measure of spread)
            - skewness: Measure of distribution asymmetry
            - percentiles: Key percentile values for distribution analysis
            
        Distribution Analysis Insights:
        - Mean vs Median: Indicates if data is skewed
        - Standard Deviation: Shows variability in sales amounts
        - Skewness: Positive = right-skewed, Negative = left-skewed
        - Percentiles: Help understand data distribution and outliers
        """
        return {
            'mean': data['total_sales'].mean(),        # Average sales amount
            'median': data['total_sales'].median(),    # Middle value (less affected by outliers)
            'std': data['total_sales'].std(),          # Standard deviation (measure of spread)
            'skewness': data['total_sales'].skew(),    # Distribution asymmetry measure
            'percentiles': data['total_sales'].quantile([0.25, 0.5, 0.75, 0.95]).to_dict()  # Key percentiles
        }