# Views Package - Presentation Layer
# Contains all view classes that handle user interface and data presentation
# following the MVC pattern's View layer responsibilities

# Base view class with common display methods
from .base_views import BaseView

# Specific view implementations for different UI concerns
from .data_views import DataView                    # Raw data and dataset information display
from .analysis_views import AnalysisView            # Business analysis results presentation
from .visualization_views import VisualizationView  # Charts and graphs generation
from .menu_views import MenuView                    # Menu navigation and user input

# Export all view classes for easy importing
__all__ = [
    'BaseView',           # Common display methods base class
    'DataView',           # Data presentation view
    'AnalysisView',       # Analysis results view
    'VisualizationView',  # Charts and visualizations view
    'MenuView'            # Menu and navigation view
]