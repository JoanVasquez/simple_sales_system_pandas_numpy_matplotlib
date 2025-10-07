# Analysis View - Business Analysis Results Presentation
# This view handles the display of analysis results, trends, and recommendations
# following the MVC pattern's View layer responsibilities

from .base_views import BaseView
from models import AnalysisResult

class AnalysisView(BaseView):
    """View class for displaying business analysis results and insights
    
    This view is responsible for:
    - Presenting analysis summaries with key performance indicators
    - Displaying business recommendations in a readable format
    - Showing trend analysis data in tabular format
    - Formatting financial and numerical data for clarity
    
    Inherits from BaseView to access common display methods
    for consistent formatting across the application.
    """

    def display_analysis_summary(self, result: AnalysisResult):
        """Display key performance indicators and summary metrics
        
        Args:
            result: AnalysisResult containing summary data
            
        Presents:
        - Total revenue with currency formatting
        - Total units sold with thousand separators
        - Average sale amount with decimal precision
        - Unique product count
        
        Uses emoji icons and consistent formatting for enhanced readability
        """
        # Display section header
        print("\n" + "=" * 50)
        print("📈 SALES ANALYSIS SUMMARY")
        print("=" * 50)

        # Extract summary data from analysis result
        summary = result.summary
        
        # Display key performance indicators with proper formatting
        print(f"💰 Total Revenue: ${summary.get('total_revenue', 0):,.2f}")        # Currency format with commas
        print(f"📦 Total Units Sold: {summary.get('total_units_sold', 0):,}")      # Integer with commas
        print(f"💵 Average Sale Amount: ${summary.get('average_sale', 0):.2f}")     # Currency with 2 decimals
        print(f"🎯 Unique Products: {summary.get('unique_products', 0)}")           # Simple integer

    def display_recommendations(self, result: AnalysisResult):
        """Display business recommendations in numbered list format
        
        Args:
            result: AnalysisResult containing recommendations list
            
        Features:
        - Numbered list format for easy reference
        - Clear section header with business focus
        - Actionable insights presentation
        """
        # Display section header
        print("\n" + "=" * 50)
        print("💡 BUSINESS RECOMMENDATIONS")
        print("=" * 50)

        # Display each recommendation with sequential numbering
        for i, recommendation in enumerate(result.recommendations, 1):
            print(f"{i}. {recommendation}")

    def display_trends(self, trends):
        """Display monthly trend analysis in tabular format
        
        Args:
            trends: DataFrame containing monthly trend data
            
        Shows:
        - Monthly revenue patterns
        - Average sale amounts over time
        - Transaction counts by month
        - Units sold trends
        
        Presents data in clean tabular format for easy analysis
        """
        # Display section header
        print("\n" + "=" * 50)
        print("📅 MONTHLY TRENDS")
        print("=" * 50)
        
        # Display trends data in formatted table
        print(trends.to_string())