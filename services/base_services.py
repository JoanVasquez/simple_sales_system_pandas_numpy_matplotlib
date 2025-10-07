# Base Services - Abstract Interface Definitions
# This module defines abstract base classes that establish contracts
# for different types of services following the Interface Segregation Principle (ISP)

from abc import ABC, abstractmethod
import pandas as pd
from models import AnalysisResult


class DataService(ABC):
    """Abstract base class for data services following Interface Segregation Principle
    
    This abstract class defines the contract that all data services must implement.
    It ensures consistent interface across different data service implementations
    while allowing for different data sources (files, databases, APIs, etc.)
    
    Key Principles:
    - Single Responsibility: Only handles data operations
    - Open/Closed: Open for extension, closed for modification
    - Interface Segregation: Focused interface for data operations only
    """

    @abstractmethod
    def load_data(self) -> pd.DataFrame:
        """Load data from the data source
        
        Returns:
            pd.DataFrame: Loaded data in pandas DataFrame format
            
        This method must be implemented by concrete data service classes
        to handle specific data loading logic (file reading, API calls, etc.)
        """
        pass

    @abstractmethod
    def validate_data(self, data: pd.DataFrame) -> bool:
        """Validate the integrity and structure of loaded data
        
        Args:
            data: DataFrame to validate
            
        Returns:
            bool: True if data is valid, False otherwise
            
        This method must be implemented to ensure data quality
        and consistency before analysis operations
        """
        pass


class AnalysisService(ABC):
    """Abstract base class for analysis services
    
    This abstract class defines the contract for all analysis services.
    It ensures consistent interface for different types of analysis
    (sales analysis, financial analysis, customer analysis, etc.)
    
    Key Principles:
    - Single Responsibility: Only handles analysis operations
    - Dependency Inversion: Depends on abstractions, not concretions
    - Open/Closed: Extensible for new analysis types
    """

    @abstractmethod
    def analyze_data(self, data: pd.DataFrame) -> AnalysisResult:
        """Perform comprehensive analysis on the provided data
        
        Args:
            data: DataFrame containing data to analyze
            
        Returns:
            AnalysisResult: Structured analysis results with summary, trends, and recommendations
            
        This method must be implemented by concrete analysis service classes
        to provide specific analysis logic for different business domains
        """
        pass