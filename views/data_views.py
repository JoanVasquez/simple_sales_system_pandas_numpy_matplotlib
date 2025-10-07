# Data View - Data Display and Information Presentation
# This view handles the display of raw data and dataset information
# following the MVC pattern's View layer responsibilities

import pandas as pd
from typing import Dict, Any
from .base_views import BaseView


class DataView(BaseView):
    """View class for displaying data-related information and raw datasets
    
    This view is responsible for:
    - Displaying basic dataset information (shape, columns, memory usage)
    - Presenting raw data samples in tabular format
    - Formatting data for user-friendly presentation
    - Handling empty datasets gracefully
    
    Inherits from BaseView to access common display methods
    for consistent formatting across the application.
    """

    def display_basic_info(self, info: Dict[str, Any]):
        """Display basic dataset information in a formatted layout
        
        Args:
            info: Dictionary containing dataset metadata including:
                - shape: Dataset dimensions (rows, columns)
                - columns: List of column names
                - memory_usage: Memory consumption information
                - date_range: Start and end dates of the data
                
        Presents information in a user-friendly format with:
        - Clear section headers
        - Formatted data presentation
        - Graceful handling of missing information
        """
        # Display section header
        print("\n" + "=" * 50)
        print("📊 DATASET INFORMATION")
        print("=" * 50)

        # Display dataset dimensions
        print(f"Dataset Shape: {info.get('shape', 'N/A')}")
        
        # Display column names as comma-separated list
        print(f"Columns: {', '.join(info.get('columns', []))}")
        
        # Display memory usage information
        print(f"Memory Usage: {info.get('memory_usage', 'N/A')}")

        # Display date range information
        date_range = info.get('date_range', {})
        print(f"Date Range: {date_range.get('start', 'N/A')} to {date_range.get('end', 'N/A')}")

    def display_raw_data(self, data: pd.DataFrame, title: str = "RAW DATA SAMPLE"):
        """Display raw data in tabular format with custom title
        
        Args:
            data: DataFrame containing data to display
            title: Custom title for the data section (default: "RAW DATA SAMPLE")
            
        Features:
        - Customizable section titles
        - Clean tabular presentation without row indices
        - Graceful handling of empty datasets
        - Consistent formatting with visual separators
        """
        # Display section header with custom title
        print(f"\n{title}")
        print("-" * 50)

        # Handle empty datasets gracefully
        if data.empty:
            print("No data available")
        else:
            # Display data in clean tabular format without row indices
            print(data.to_string(index=False))
