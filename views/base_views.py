# Base View - Common Display Methods
# This base class provides common display methods used across all view classes
# following the Template Method pattern for consistent user interface

class BaseView:
    """Base view class following Template Method pattern
    
    This abstract base class provides common display methods that are
    inherited by all specific view classes to ensure consistent
    user interface and messaging throughout the application.
    
    Key Principles:
    - Template Method Pattern: Defines common interface for all views
    - Consistent Messaging: Standardized success, error, and info messages
    - DRY Principle: Avoids code duplication across view classes
    
    Common Methods:
    - display_message: General information messages
    - display_error: Error messages with consistent formatting
    - display_success: Success messages with visual indicators
    """

    def display_message(self, message: str):
        """Display a general information message
        
        Args:
            message: Text message to display to the user
            
        Features:
        - Adds newline for proper spacing
        - Consistent formatting across the application
        - Used for informational updates and status messages
        """
        print(f"\n{message}")

    def display_error(self, error: str):
        """Display an error message with visual indicator
        
        Args:
            error: Error message text to display
            
        Features:
        - Red X emoji for visual error indication
        - Consistent "Error:" prefix
        - Newline for proper spacing
        - Used for validation errors, operation failures, etc.
        """
        print(f"\n❌ Error: {error}")

    def display_success(self, message: str):
        """Display a success message with visual indicator
        
        Args:
            message: Success message text to display
            
        Features:
        - Green checkmark emoji for visual success indication
        - Newline for proper spacing
        - Used for successful operations, confirmations, etc.
        """
        print(f"\n✅ {message}")