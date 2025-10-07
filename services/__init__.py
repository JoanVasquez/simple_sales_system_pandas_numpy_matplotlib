# Services Package - Business Logic and Data Operations Layer
# Contains all service classes that handle business logic, data operations,
# and analysis following the Service Layer pattern

# Abstract base classes defining service contracts
from .base_services import DataService, AnalysisService

# Concrete service implementations
from .data_services import SalesDataService          # Data loading and validation
from .analysis_services import SalesAnalysisService  # Business analysis logic
from .statistical_services import StatisticalService # Statistical calculations

# Export all service classes for easy importing
__all__ = [
    'DataService',           # Abstract data service interface
    'AnalysisService',       # Abstract analysis service interface
    'SalesDataService',      # Concrete data service implementation
    'SalesAnalysisService',  # Concrete analysis service implementation
    'StatisticalService'     # Statistical analysis service
]