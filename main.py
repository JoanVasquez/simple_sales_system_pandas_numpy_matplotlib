# Sales Analysis Application - Main Entry Point
# This application follows the MVC (Model-View-Controller) architectural pattern
# for clean separation of concerns and maintainable code structure

from controllers import SalesController
from views import MenuView, DataView, AnalysisView, VisualizationView


class SalesAnalysisApp:
    """Main application class following Singleton pattern
    
    This class orchestrates the entire sales analysis application by:
    - Managing the application lifecycle
    - Coordinating between different views and controllers
    - Handling user interactions and menu navigation
    - Maintaining application state (data_loaded flag)
    """

    def __init__(self):
        """Initialize the application with all necessary components
        
        Creates instances of:
        - Controller: Handles business logic and data operations
        - Views: Handle user interface and data presentation
        - State tracking: Monitors whether data has been loaded
        """
        # Controller layer - handles business logic and data operations
        self.controller = SalesController()
        
        # View layer - handles user interface and presentation
        self.menu_view = MenuView()          # Main menu and navigation
        self.data_view = DataView()          # Raw data display
        self.analysis_view = AnalysisView()  # Analysis results display
        self.viz_view = VisualizationView()  # Charts and visualizations
        
        # Application state - tracks if data has been successfully loaded
        self.data_loaded = False

    def run(self):
        """Main application loop - handles user interaction and menu navigation
        
        This method:
        1. Displays welcome message
        2. Shows main menu options
        3. Processes user choices
        4. Routes to appropriate functionality
        5. Handles errors gracefully
        6. Continues until user chooses to exit
        """
        # Display welcome message to introduce the application
        self.menu_view.display_welcome()

        # Main application loop - continues until user exits
        while True:
            # Display menu options to user
            self.menu_view.display_main_menu()
            choice = self.menu_view.get_user_choice()

            try:
                # Route user choice to appropriate functionality
                if choice == '1':
                    self.load_data()                    # Load and validate sales data
                elif choice == '2':
                    self.display_dataset_info()         # Show basic dataset information
                elif choice == '3':
                    self.comprehensive_analysis()       # Perform full analysis with recommendations
                elif choice == '4':
                    self.product_analysis()             # Analyze product performance
                elif choice == '5':
                    self.regional_analysis()            # Analyze regional sales distribution
                elif choice == '6':
                    self.statistical_analysis()         # Show statistical metrics and correlations
                elif choice == '7':
                    self.visualizations()               # Generate charts and graphs
                elif choice == '8':
                    self.raw_data()                     # Display sample raw data
                elif choice == '9':
                    # Exit application gracefully
                    self.menu_view.display_success("Thank you for using Sales Data Analysis System!")
                    break
                else:
                    # Handle invalid menu choices
                    self.menu_view.display_error("Invalid choice. Please try again.")
            except Exception as e:
                # Global error handler - catches and displays any unexpected errors
                self.menu_view.display_error(f"An error occurred: {e}")

    def load_data(self):
        """Load and validate sales data from the data service
        
        This method:
        1. Displays loading message to user
        2. Calls controller to load and validate data
        3. Updates application state based on success/failure
        4. Provides user feedback on the operation result
        """
        # Inform user that data loading is in progress
        self.menu_view.display_message("Loading sales data...")

        # Attempt to load and validate data through controller
        if self.controller.load_and_validate_data():
            # Update application state - data is now available for analysis
            self.data_loaded = True
            self.menu_view.display_success("Data loaded and validated successfully!")
        else:
            # Data loading failed - keep data_loaded as False
            self.menu_view.display_error("Failed to load or validate data!")

    def display_dataset_info(self):
        """Display basic dataset information including shape, columns, and date range
        
        Shows:
        - Dataset dimensions (rows x columns)
        - Column names and types
        - Memory usage
        - Date range of the data
        """
        # Check if data has been loaded before proceeding
        if not self.data_loaded:
            self.menu_view.display_error("Please load data first!")
            return

        # Get basic dataset information from controller
        info = self.controller.get_basic_info()
        # Display the information using the data view
        self.data_view.display_basic_info(info)

    def comprehensive_analysis(self):
        """Perform comprehensive sales analysis with trends and recommendations
        
        This analysis includes:
        - Revenue and sales metrics summary
        - Monthly trends analysis
        - Business recommendations based on data patterns
        """
        # Ensure data is loaded before analysis
        if not self.data_loaded:
            self.menu_view.display_error("Please load data first!")
            return

        # Get comprehensive analysis results from controller
        result = self.controller.perform_comprehensive_analysis()
        
        # Display different aspects of the analysis using appropriate views
        self.analysis_view.display_analysis_summary(result)    # Key metrics and totals
        self.analysis_view.display_trends(result.trends)       # Monthly trend data
        self.analysis_view.display_recommendations(result)     # Business insights

    def product_analysis(self):
        """Display detailed product performance analysis
        
        Shows for each product:
        - Total revenue generated
        - Average sale amount
        - Number of transactions
        - Total units sold
        - Average unit price
        """
        # Verify data availability
        if not self.data_loaded:
            self.menu_view.display_error("Please load data first!")
            return

        # Get product analysis data from controller
        product_analysis = self.controller.get_product_analysis()
        # Display the analysis results in tabular format
        self.data_view.display_raw_data(product_analysis, "PRODUCT ANALYSIS")

    def regional_analysis(self):
        """Display regional sales performance analysis
        
        Shows for each region:
        - Total revenue by region
        - Average sale amount per region
        - Number of transactions per region
        - Total units sold per region
        """
        # Check data availability
        if not self.data_loaded:
            self.menu_view.display_error("Please load data first!")
            return

        # Get regional analysis data from controller
        regional_analysis = self.controller.get_regional_analysis()
        # Display the regional analysis in tabular format
        self.data_view.display_raw_data(regional_analysis, "REGIONAL ANALYSIS")

    def statistical_analysis(self):
        """Display advanced statistical analysis of sales data
        
        Includes:
        - Correlation matrix between numerical variables
        - Sales distribution statistics (mean, median, std deviation)
        - Percentile analysis for sales amounts
        - Skewness analysis to understand data distribution shape
        """
        # Ensure data is available for statistical analysis
        if not self.data_loaded:
            self.menu_view.display_error("Please load data first!")
            return

        # Get statistical analysis results from controller
        stats = self.controller.get_statistical_analysis()

        # Display statistical analysis header
        print("\n" + "=" * 50)
        print("📊 STATISTICAL ANALYSIS")
        print("=" * 50)

        # Display correlation matrix between numerical variables
        print("\nCorrelation Matrix:")
        print(stats['correlation'])

        # Display sales distribution statistics
        print("\nSales Distribution:")
        distribution = stats['distribution']
        # Show all distribution metrics except percentiles (handled separately)
        for key, value in distribution.items():
            if key != 'percentiles':
                print(f"{key.replace('_', ' ').title()}: {value:.2f}")

        # Display percentile analysis for sales amounts
        print("\nPercentiles:")
        for percentile, value in distribution['percentiles'].items():
            print(f"{percentile * 100}th: ${value:.2f}")

    def visualizations(self):
        """Display visualization menu and generate charts
        
        Available visualizations:
        1. Sales Trends - Line chart showing monthly sales over time
        2. Product Performance - Bar chart comparing product revenues
        3. Regional Distribution - Pie chart showing sales by region
        
        All charts are saved as PNG files in the plots/ directory
        """
        # Check if data is loaded before creating visualizations
        if not self.data_loaded:
            self.menu_view.display_error("Please load data first!")
            return

        # Get raw data from controller for visualization
        data = self.controller._data

        # Display visualization menu options
        print("\n" + "=" * 50)
        print("📊 VISUALIZATIONS MENU")
        print("=" * 50)
        print("1. 📈 Sales Trends")           # Monthly sales line chart
        print("2. 🎯 Product Performance")    # Product revenue bar chart
        print("3. 🌍 Regional Distribution")  # Regional sales pie chart
        print("4. ↩️  Back to Main Menu")

        # Get user's visualization choice
        viz_choice = input("Enter your choice (1-4): ").strip()

        # Route to appropriate visualization method
        if viz_choice == '1':
            # Generate monthly sales trends line chart
            self.viz_view.plot_sales_trends(data)
        elif viz_choice == '2':
            # Generate product performance bar chart
            self.viz_view.plot_product_performance(data)
        elif viz_choice == '3':
            # Generate regional distribution pie chart
            self.viz_view.plot_regional_distribution(data)
        elif viz_choice == '4':
            # Return to main menu
            return
        else:
            # Handle invalid visualization choice
            self.menu_view.display_error("Invalid choice!")

    def raw_data(self):
        """Display a sample of the raw sales data
        
        Shows the first 10 rows of the dataset with all columns:
        - date: Transaction date
        - product: Product name
        - category: Product category
        - quantity: Units sold
        - unit_price: Price per unit
        - region: Sales region
        - total_sales: Calculated total (quantity * unit_price)
        """
        # Verify data is loaded
        if not self.data_loaded:
            self.menu_view.display_error("Please load data first!")
            return

        # Get sample of raw data from controller (default: 10 rows)
        raw_data = self.controller.get_raw_data()
        # Display the raw data sample in tabular format
        self.data_view.display_raw_data(raw_data)


# Application entry point - runs when script is executed directly
if __name__ == "__main__":
    # Create and run the sales analysis application
    app = SalesAnalysisApp()
    app.run()