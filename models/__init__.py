# Models Package - Data Structure Definitions
# Contains all data models and structures used throughout the application
# following the principle of type-safe data representation

from .data_models import SalesData
from .analysis_models import AnalysisResult

# Export all model classes for easy importing
__all__ = ['SalesData', 'AnalysisResult']