# Sales Analysis Service - Business Intelligence Layer
# This service contains the core business logic for analyzing sales data
# and generating actionable insights and recommendations

import pandas as pd
from typing import List, Dict
from .base_services import AnalysisService
from models import AnalysisResult

class SalesAnalysisService(AnalysisService):
    """Service class for performing comprehensive sales data analysis
    
    This service implements business intelligence logic including:
    - Revenue and performance metric calculations
    - Time-based trend analysis
    - Pattern recognition and insight generation
    - Business recommendation algorithms
    
    Inherits from AnalysisService to ensure consistent interface
    across different types of analysis services.
    """

    def analyze_data(self, data: pd.DataFrame) -> AnalysisResult:
        """Perform comprehensive analysis of sales data
        
        Args:
            data: Sales DataFrame with transaction records
            
        Returns:
            AnalysisResult: Structured analysis containing summary, trends, and recommendations
            
        Analysis Process:
        1. Calculate key performance indicators (KPIs)
        2. Generate monthly trend analysis
        3. Create business recommendations based on patterns
        4. Package results in structured format
        """
        # Calculate key performance indicators and summary metrics
        summary = {
            'total_revenue': data['total_sales'].sum(),        # Total revenue across all sales
            'average_sale': data['total_sales'].mean(),        # Average transaction value
            'total_units_sold': data['quantity'].sum(),        # Total units sold
            'unique_products': data['product'].nunique(),      # Number of different products
            'date_range': {
                'start': data['date'].min(),                   # Earliest transaction date
                'end': data['date'].max()                      # Latest transaction date
            }
        }

        # Generate monthly trend analysis
        # Group by month and calculate key metrics for trend analysis
        monthly_trends = data.groupby(data['date'].dt.to_period('M')).agg({
            'total_sales': ['sum', 'mean', 'count'],  # Revenue, avg sale, transaction count
            'quantity': 'sum'                         # Total units sold per month
        }).round(2)

        # Rename columns for clarity in presentation
        monthly_trends.columns = ['monthly_revenue', 'avg_sale_amount', 'transaction_count', 'units_sold']

        # Generate business recommendations based on data patterns
        recommendations = self._generate_recommendations(data, summary)

        # Package all analysis results into structured format
        return AnalysisResult(
            summary=summary,
            trends=monthly_trends,
            recommendations=recommendations
        )

    def _generate_recommendations(self, data: pd.DataFrame, summary: Dict) -> List[str]:
        """Generate actionable business recommendations based on data analysis
        
        Args:
            data: Sales DataFrame with transaction records
            summary: Dictionary containing key performance metrics
            
        Returns:
            List[str]: List of business recommendations and insights
            
        Recommendation Algorithm:
        1. Analyze product performance to identify top and bottom performers
        2. Evaluate regional performance to find growth opportunities
        3. Identify seasonal patterns for promotional planning
        4. Generate specific, actionable recommendations
        """
        recommendations = []

        # Analyze product performance by total revenue
        product_performance = data.groupby('product')['total_sales'].sum().sort_values(ascending=False)

        # Identify best and worst performing products
        best_product = product_performance.index[0]   # Highest revenue product
        worst_product = product_performance.index[-1] # Lowest revenue product

        # Generate product-focused recommendations
        recommendations.append(f"Focus on {best_product} - highest revenue generator")
        recommendations.append(f"Review performance of {worst_product} - lowest revenue")

        # Analyze regional performance to identify market opportunities
        region_performance = data.groupby('region')['total_sales'].sum()
        best_region = region_performance.idxmax()  # Top performing region

        # Generate region-focused recommendation
        recommendations.append(f"Expand marketing in {best_region} - top performing region")

        # Analyze seasonal patterns by month
        monthly_revenue = data.groupby(data['date'].dt.month)['total_sales'].sum()
        best_month = monthly_revenue.idxmax()  # Peak sales month

        # Generate seasonal recommendation
        recommendations.append(f"Plan promotions for month {best_month} - peak sales period")

        return recommendations
