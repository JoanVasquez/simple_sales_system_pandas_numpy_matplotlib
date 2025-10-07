# Analysis Result Models - Analysis Output Structures
# This module defines data structures for storing and passing analysis results
# between different layers of the application

from dataclasses import dataclass
from typing import Dict, Any, List
import pandas as pd

@dataclass
class AnalysisResult:
    """Data class representing comprehensive analysis results
    
    This class encapsulates all outputs from a comprehensive sales analysis:
    - Summary metrics and key performance indicators
    - Time-based trends and patterns
    - Business recommendations based on data insights
    
    Used to pass structured analysis results from the service layer
    to the view layer for presentation to users.
    
    Attributes:
        summary: Dictionary containing key metrics like total revenue,
                average sales, unique products, etc.
        trends: DataFrame with time-based analysis (monthly trends,
               seasonal patterns, growth rates)
        recommendations: List of actionable business insights and
                        suggestions based on data analysis
    """
    summary: Dict[str, Any]    # Key metrics (revenue, averages, counts)
    trends: pd.DataFrame       # Time-based analysis data
    recommendations: List[str] # Business insights and suggestions