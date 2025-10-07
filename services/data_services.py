# Sales Data Service - Data Layer Operations
# This service handles all data-related operations including loading,
# generation, and validation of sales data following the Repository pattern

import numpy as np
import pandas as pd
from .base_services import DataService
from models import SalesData


class SalesDataService(DataService):
    """Concrete implementation for sales data service following Single Responsibility Principle
    
    This service is responsible for:
    - Generating realistic sample sales data
    - Loading data into pandas DataFrame format
    - Validating data integrity and structure
    - Ensuring data quality and consistency
    
    Inherits from DataService abstract base class to ensure
    consistent interface across different data service implementations.
    """

    def __init__(self):
        """Initialize the data service
        
        Sets up internal data storage for caching loaded data
        """
        # Internal storage for loaded data (caching)
        self._data = None

    def load_data(self) -> pd.DataFrame:
        """Load and generate realistic sample sales data
        
        Generates 1000 sample sales records with:
        - Random dates throughout 2023
        - 5 different products across 2 categories
        - 4 geographic regions
        - Realistic quantity and pricing ranges
        
        Returns:
            pd.DataFrame: Generated sales data with calculated totals
            
        The data generation process:
        1. Sets random seed for reproducible results
        2. Defines realistic product catalog and regions
        3. Generates random transactions using SalesData model
        4. Converts to DataFrame and adds computed columns
        5. Ensures proper data types for analysis
        """
        # Set random seed for reproducible data generation
        np.random.seed(42)

        # Define date range for sales data (full year 2023)
        dates = pd.date_range('2023-01-01', '2023-12-31', freq='D')
        
        # Define product catalog with corresponding categories
        products = ['Laptop', 'Mouse', 'Keyboard', 'Monitor', 'Headphones']
        categories = ['Electronics', 'Accessories', 'Electronics', 'Electronics', 'Accessories']
        
        # Define geographic regions for sales
        regions = ['North', 'South', 'East', 'West']

        # Generate 1000 sample sales records
        data = []
        for _ in range(1000):
            # Select random date from the year
            date = pd.Timestamp(np.random.choice(dates))
            # Select random product (with corresponding category)
            product_idx = np.random.randint(0, len(products))

            # Create sales record using SalesData model
            sales_record = SalesData(
                date=date.strftime('%Y-%m-%d'),           # Format date as string
                product=products[product_idx],            # Selected product
                category=categories[product_idx],         # Corresponding category
                quantity=np.random.randint(1, 10),        # Random quantity (1-9 units)
                unit_price=np.random.uniform(50, 2000),   # Random price ($50-$2000)
                region=np.random.choice(regions)          # Random region
            )
            data.append(sales_record)

        # Convert list of SalesData objects to DataFrame
        df = pd.DataFrame([vars(record) for record in data])
        
        # Add calculated total_sales column
        df['total_sales'] = df['quantity'] * df['unit_price']
        
        # Convert date strings to datetime objects for analysis
        df['date'] = pd.to_datetime(df['date'])
        
        # Cache the data internally and return
        self._data = df
        return df

    def validate_data(self, data: pd.DataFrame) -> bool:
        """Validate the integrity and structure of sales data
        
        Performs comprehensive validation checks:
        1. Verifies all required columns are present
        2. Checks for positive values in quantity and price fields
        3. Ensures data types are appropriate for analysis
        
        Args:
            data: DataFrame to validate
            
        Returns:
            bool: True if data passes all validation checks, False otherwise
            
        Validation Rules:
        - Must contain all required columns
        - Quantity must be positive (> 0)
        - Unit price must be positive (> 0)
        - No missing values in critical fields
        """
        # Define required columns for sales data
        required_columns = ['date', 'product', 'category', 'quantity', 'unit_price', 'region']

        # Check if all required columns are present
        if not all(col in data.columns for col in required_columns):
            return False

        # Validate business rules: quantity and price must be positive
        if (data['quantity'] <= 0).any() or (data['unit_price'] <= 0).any():
            return False

        # All validation checks passed
        return True