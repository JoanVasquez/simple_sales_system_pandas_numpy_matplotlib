# Menu View - User Interface for Navigation
# This view handles the main menu display and user input collection
# following the MVC pattern's View layer responsibilities

from .base_views import BaseView


class MenuView(BaseView):
    """View class for displaying menu interface and handling user navigation
    
    This view is responsible for:
    - Displaying the main application menu with all available options
    - Collecting and validating user input
    - Providing welcome messages and system introduction
    - Handling keyboard interrupts gracefully
    
    Inherits from BaseView to access common display methods
    for consistent messaging across the application.
    """

    def display_main_menu(self):
        """Display the main application menu with all available options
        
        Shows a formatted menu with:
        - Application title and branding
        - Numbered options for all available features
        - Visual separators for better readability
        - Emoji icons for enhanced user experience
        """
        # Display formatted menu header
        print("\n" + "=" * 50)
        print("🏪 SALES DATA ANALYSIS SYSTEM")
        print("=" * 50)
        
        # Display all available menu options with icons
        print("1. 📊 Load and Validate Data")      # Data loading functionality
        print("2. ℹ️  Display Dataset Info")        # Basic dataset information
        print("3. 📈 Comprehensive Analysis")     # Full business analysis
        print("4. 🎯 Product Analysis")           # Product performance analysis
        print("5. 🌍 Regional Analysis")          # Regional sales analysis
        print("6. 📊 Statistical Analysis")       # Advanced statistical analysis
        print("7. 📉 View Visualizations")       # Charts and graphs
        print("8. 📋 View Raw Data")             # Sample data display
        print("9. 🚪 Exit")                     # Application exit
        print("-" * 50)

    def get_user_choice(self) -> str:
        """Get user's menu choice with error handling
        
        Returns:
            str: User's choice (1-9) or "9" if interrupted
            
        Handles:
        - Normal user input collection
        - Keyboard interrupt (Ctrl+C) by returning exit choice
        - Input sanitization (strip whitespace)
        """
        try:
            # Get user input and remove leading/trailing whitespace
            return input("Enter your choice (1-9): ").strip()
        except KeyboardInterrupt:
            # Handle Ctrl+C gracefully by returning exit choice
            return "9"

    def display_welcome(self):
        """Display welcome message and system introduction
        
        Provides:
        - Friendly welcome message
        - Brief description of system capabilities
        - Technology stack information (NumPy, Pandas, Matplotlib)
        """
        print("Welcome to the Sales Data Analysis System!")
        print("This system will help you analyze sales data using NumPy, Pandas, and Matplotlib.")