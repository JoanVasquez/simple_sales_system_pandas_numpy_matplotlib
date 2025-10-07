# Sales Data Models - Data Structure Definitions
# This module defines the core data structures used throughout the application
# using Python dataclasses for clean, type-safe data representation

from dataclasses import dataclass


@dataclass
class SalesData:
    """Data class representing a single sales transaction record
    
    This class defines the structure of individual sales records with:
    - Type hints for all fields to ensure data integrity
    - Computed property for total sales calculation
    - Immutable structure using dataclass decorator
    
    Attributes:
        date: Transaction date in string format (YYYY-MM-DD)
        product: Name of the product sold
        category: Product category (Electronics, Accessories, etc.)
        quantity: Number of units sold in this transaction
        unit_price: Price per individual unit
        region: Geographic region where sale occurred
    """
    date: str          # Transaction date (e.g., "2023-01-15")
    product: str       # Product name (e.g., "Laptop", "Mouse")
    category: str      # Product category (e.g., "Electronics")
    quantity: int      # Units sold (must be positive integer)
    unit_price: float  # Price per unit (must be positive)
    region: str        # Sales region (North, South, East, West)

    @property
    def total_sales(self) -> float:
        """Calculate total sales amount for this transaction
        
        Returns:
            float: Total sales (quantity * unit_price)
            
        This computed property ensures consistent calculation
        of total sales across the application
        """
        return self.quantity * self.unit_price