# Sales Controller - Business Logic Layer
# This controller acts as an intermediary between the view layer and service layer
# following the MVC pattern and Single Responsibility Principle

from typing import Dict, Any
import pandas as pd
from services import SalesDataService, SalesAnalysisService, StatisticalService
from models import AnalysisResult


class SalesController:
    """Controller class that manages business logic and coordinates between services
    
    Responsibilities:
    - Orchestrate data operations through service layer
    - Coordinate between different services (data, analysis, statistics)
    - Provide a clean interface for the view layer
    - Handle data transformation and aggregation
    - Maintain application data state
    """

    def __init__(self):
        """Initialize controller with required services
        
        Creates instances of:
        - SalesDataService: Handles data loading and validation
        - SalesAnalysisService: Performs business analysis
        - StatisticalService: Provides statistical calculations
        """
        # Service layer dependencies - each handles specific domain logic
        self.data_service = SalesDataService()        # Data operations (load, validate)
        self.analysis_service = SalesAnalysisService() # Business analysis logic
        self.stats_service = StatisticalService()     # Statistical calculations
        
        # Internal data storage - holds loaded dataset
        self._data = None

    def load_and_validate_data(self) -> bool:
        """Load sales data and validate its integrity
        
        Returns:
            bool: True if data loaded and validated successfully, False otherwise
            
        Process:
        1. Delegates data loading to data service
        2. Validates data structure and content
        3. Stores data internally for future operations
        4. Handles any loading/validation errors gracefully
        """
        try:
            # Load data through data service (generates sample sales data)
            self._data = self.data_service.load_data()
            # Validate data structure and content integrity
            return self.data_service.validate_data(self._data)
        except Exception as e:
            # Handle any errors during data loading/validation
            print(f"Error loading data: {e}")
            return False

    def get_basic_info(self) -> Dict[str, Any]:
        """Get basic information about the loaded dataset
        
        Returns:
            Dict containing:
            - shape: Dataset dimensions (rows, columns)
            - columns: List of column names
            - memory_usage: Memory consumption in MB
            - date_range: Start and end dates of the data
        """
        # Return empty dict if no data is loaded
        if self._data is None:
            return {}

        # Compile basic dataset information
        return {
            'shape': self._data.shape,                                                    # (rows, columns)
            'columns': list(self._data.columns),                                         # Column names
            'memory_usage': f"{self._data.memory_usage(deep=True).sum() / 1024 ** 2:.2f} MB",  # Memory usage
            'date_range': {
                'start': self._data['date'].min(),                                       # Earliest date
                'end': self._data['date'].max()                                          # Latest date
            }
        }

    def perform_comprehensive_analysis(self) -> AnalysisResult:
        """Perform comprehensive business analysis of sales data
        
        Returns:
            AnalysisResult: Contains summary metrics, trends, and recommendations
            
        Raises:
            ValueError: If no data has been loaded
            
        The analysis includes:
        - Revenue and sales summaries
        - Monthly trend analysis
        - Business recommendations based on patterns
        """
        # Ensure data is available before analysis
        if self._data is None:
            raise ValueError("Data not loaded. Please load data first.")

        # Delegate comprehensive analysis to analysis service
        return self.analysis_service.analyze_data(self._data)

    def get_product_analysis(self) -> pd.DataFrame:
        """Generate detailed product performance analysis
        
        Returns:
            DataFrame with columns:
            - product: Product name
            - category: Product category
            - total_revenue: Sum of all sales for the product
            - avg_sale: Average sale amount per transaction
            - transaction_count: Number of transactions
            - total_units: Total units sold
            - avg_unit_price: Average price per unit
        """
        # Return empty DataFrame if no data loaded
        if self._data is None:
            return pd.DataFrame()

        # Group by product and category, then aggregate key metrics
        product_analysis = self._data.groupby(['product', 'category']).agg({
            'total_sales': ['sum', 'mean', 'count'],  # Revenue metrics
            'quantity': 'sum',                        # Total units sold
            'unit_price': 'mean'                      # Average unit price
        }).round(2)

        # Rename columns for clarity
        product_analysis.columns = ['total_revenue', 'avg_sale', 'transaction_count', 'total_units', 'avg_unit_price']

        # Reset index to make product and category regular columns
        product_analysis = product_analysis.reset_index()

        return product_analysis

    def get_regional_analysis(self) -> pd.DataFrame:
        """Generate regional sales performance analysis
        
        Returns:
            DataFrame with columns:
            - region: Geographic region (North, South, East, West)
            - total_revenue: Sum of all sales in the region
            - avg_sale: Average sale amount per transaction
            - transaction_count: Number of transactions in region
            - total_units: Total units sold in region
        """
        # Return empty DataFrame if no data loaded
        if self._data is None:
            return pd.DataFrame()

        # Group by region and aggregate sales metrics
        regional_analysis = self._data.groupby('region').agg({
            'total_sales': ['sum', 'mean', 'count'],  # Revenue and transaction metrics
            'quantity': 'sum'                         # Total units sold
        }).round(2)

        # Rename columns for clarity
        regional_analysis.columns = ['total_revenue', 'avg_sale', 'transaction_count', 'total_units']

        # Reset index to make region a regular column
        regional_analysis = regional_analysis.reset_index()

        return regional_analysis

    def get_statistical_analysis(self) -> Dict[str, Any]:
        """Get comprehensive statistical analysis of sales data
        
        Returns:
            Dict containing:
            - correlation: Correlation matrix between numerical variables
            - distribution: Sales distribution statistics (mean, median, std, percentiles)
            
        Uses statistical service to perform advanced mathematical analysis
        """
        # Return empty dict if no data loaded
        if self._data is None:
            return {}

        # Delegate statistical calculations to statistics service
        return {
            'correlation': self.stats_service.calculate_correlation(self._data),  # Variable correlations
            'distribution': self.stats_service.sales_distribution(self._data)     # Distribution metrics
        }

    def get_raw_data(self, sample_size: int = 10) -> pd.DataFrame:
        """Get a sample of the raw sales data for inspection
        
        Args:
            sample_size: Number of rows to return (default: 10)
            
        Returns:
            DataFrame containing the first 'sample_size' rows of the dataset
            
        Useful for:
        - Data quality inspection
        - Understanding data structure
        - Debugging data issues
        """
        # Return empty DataFrame if no data loaded
        if self._data is None:
            return pd.DataFrame()

        # Return first 'sample_size' rows of the dataset
        return self._data.head(sample_size)