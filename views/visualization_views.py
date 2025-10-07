# Visualization View - Chart and Graph Generation
# This view handles the creation and saving of data visualizations
# using matplotlib for business intelligence and data presentation

import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime
from .base_views import BaseView


class VisualizationView(BaseView):
    """View class for creating and managing data visualizations
    
    This view is responsible for:
    - Generating various types of charts (line, bar, pie)
    - Saving visualizations as high-quality PNG files
    - Managing plot directories and file naming
    - Providing visual business intelligence insights
    
    Supported Visualizations:
    - Sales trends over time (line charts)
    - Product performance comparison (bar charts)
    - Regional distribution analysis (pie charts)
    
    All charts are automatically saved with timestamps for version control.
    """
    
    def __init__(self, save_dir: str = "plots"):
        """Initialize visualization view with plot directory
        
        Args:
            save_dir: Directory to save generated plots (default: "plots")
            
        Creates the plots directory if it doesn't exist to ensure
        all visualizations can be saved successfully.
        """
        # Set directory for saving generated plots
        self.save_dir = save_dir
        # Create plots directory if it doesn't exist
        os.makedirs(save_dir, exist_ok=True)

    def _save_plot(self, filename: str) -> str:
        """Save the current matplotlib plot with timestamp and return file path
        
        Args:
            filename: Base filename for the plot (e.g., "sales_trends.png")
            
        Returns:
            str: Full file path of the saved plot
            
        Features:
        - Adds timestamp prefix for version control
        - High DPI (300) for publication-quality images
        - Tight bounding box to minimize whitespace
        - Automatic memory cleanup by closing figures
        """
        # Generate timestamp for unique filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Create full file path with timestamp prefix
        filepath = os.path.join(self.save_dir, f"{timestamp}_{filename}")
        # Save plot with high quality settings
        plt.savefig(filepath, dpi=300, bbox_inches='tight')
        # Close figure to free memory and prevent display issues
        plt.close()
        return filepath

    def plot_sales_trends(self, data: pd.DataFrame) -> str:
        """Generate monthly sales trends line chart
        
        Args:
            data: Sales DataFrame with date and total_sales columns
            
        Returns:
            str: File path of saved plot, empty string if error occurred
            
        Creates a line chart showing:
        - Monthly sales totals over time
        - Clear trend visualization with markers
        - Professional formatting with grid and labels
        - Rotated x-axis labels for readability
        
        Chart Features:
        - 12x6 inch figure size for optimal viewing
        - Blue line with circular markers
        - Grid for easier value reading
        - Bold title and clear axis labels
        """
        try:
            # Aggregate sales data by month
            monthly_data = data.groupby(data['date'].dt.to_period('M'))['total_sales'].sum()

            # Create figure with specified size
            plt.figure(figsize=(12, 6))
            
            # Plot line chart with markers
            monthly_data.plot(kind='line', marker='o', color='b', linewidth=2)
            
            # Add chart formatting
            plt.title('Monthly Sales Trends', fontsize=14, fontweight='bold')
            plt.xlabel('Month')
            plt.ylabel('Total Sales ($)')
            plt.grid(True, alpha=0.3)  # Light grid for readability
            plt.xticks(rotation=45)    # Rotate month labels
            plt.tight_layout()         # Optimize spacing

            # Save plot and notify user
            filepath = self._save_plot("sales_trends.png")
            self.display_success(f"Sales trends plot saved: {filepath}")
            return filepath

        except Exception as e:
            # Handle any plotting errors gracefully
            self.display_error(f"Error creating trend plot: {e}")
            return ""

    def plot_product_performance(self, data: pd.DataFrame) -> str:
        """Generate product performance comparison bar chart
        
        Args:
            data: Sales DataFrame with product and total_sales columns
            
        Returns:
            str: File path of saved plot, empty string if error occurred
            
        Creates a bar chart showing:
        - Total revenue by product in descending order
        - Value labels on top of each bar
        - Professional color scheme and formatting
        - Clear comparison of product performance
        
        Chart Features:
        - 10x6 inch figure size for optimal viewing
        - Sky blue bars with transparency
        - Currency-formatted value labels
        - Rotated product names for readability
        """
        try:
            # Aggregate and sort product sales data
            product_sales = data.groupby('product')['total_sales'].sum().sort_values(ascending=False)

            # Create figure with specified size
            plt.figure(figsize=(10, 6))
            
            # Create bar chart
            bars = plt.bar(product_sales.index, product_sales.values, color='skyblue', alpha=0.7)
            
            # Add chart formatting
            plt.title('Product Performance by Revenue', fontsize=14, fontweight='bold')
            plt.xlabel('Product')
            plt.ylabel('Total Revenue ($)')
            plt.xticks(rotation=45)  # Rotate product names

            # Add value labels on top of bars
            for bar in bars:
                height = bar.get_height()
                plt.text(bar.get_x() + bar.get_width() / 2., height,
                         f'${height:,.0f}',  # Currency format with commas
                         ha='center', va='bottom', fontweight='bold')

            # Optimize layout and save
            plt.tight_layout()
            filepath = self._save_plot("product_performance.png")
            self.display_success(f"Product performance plot saved: {filepath}")
            return filepath

        except Exception as e:
            # Handle any plotting errors gracefully
            self.display_error(f"Error creating product performance plot: {e}")
            return ""

    def plot_regional_distribution(self, data: pd.DataFrame) -> str:
        """Generate regional sales distribution pie chart
        
        Args:
            data: Sales DataFrame with region and total_sales columns
            
        Returns:
            str: File path of saved plot, empty string if error occurred
            
        Creates a pie chart showing:
        - Percentage distribution of sales by region
        - Color-coded segments for easy identification
        - Percentage labels on each segment
        - Professional styling with custom colors
        
        Chart Features:
        - 8x8 inch square figure for balanced pie chart
        - Custom color palette for visual appeal
        - White, bold percentage labels for readability
        - 90-degree start angle for optimal positioning
        """
        try:
            # Aggregate sales data by region
            regional_sales = data.groupby('region')['total_sales'].sum()

            # Create square figure for balanced pie chart
            plt.figure(figsize=(8, 8))
            
            # Define custom color palette for regions
            colors = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99']  # Soft, distinguishable colors
            
            # Create pie chart with percentage labels
            wedges, texts, autotexts = plt.pie(regional_sales.values,
                                               labels=regional_sales.index,
                                               autopct='%1.1f%%',    # Show percentages with 1 decimal
                                               startangle=90,        # Start from top
                                               colors=colors)

            # Style the percentage text for better visibility
            for autotext in autotexts:
                autotext.set_color('white')      # White text on colored background
                autotext.set_fontweight('bold')  # Bold for better readability

            # Add chart title
            plt.title('Regional Sales Distribution', fontsize=14, fontweight='bold')

            # Save plot and notify user
            filepath = self._save_plot("regional_distribution.png")
            self.display_success(f"Regional distribution plot saved: {filepath}")
            return filepath

        except Exception as e:
            # Handle any plotting errors gracefully
            self.display_error(f"Error creating regional distribution plot: {e}")
            return ""