"""
Database Configuration File
Update these credentials to match your MySQL database setup
"""

# Database connection parameters
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',  # Update with your MySQL username
    'password': '',  # Update with your MySQL password
    'database': 'supply_db',
    'port': 3306,
    'charset': 'utf8mb4'
}

# Alternative: Use connection string for SQLAlchemy
CONNECTION_STRING = f"mysql+pymysql://{DB_CONFIG['user']}:{DB_CONFIG['password']}@{DB_CONFIG['host']}:{DB_CONFIG['port']}/{DB_CONFIG['database']}"

# Visualization settings
PLOT_STYLE = 'seaborn-v0_8-darkgrid'
FIGURE_SIZE = (12, 6)
DPI = 100
COLOR_PALETTE = 'Set2'

# Output directories
OUTPUT_DIR = 'output'
CHARTS_DIR = 'output/charts'
REPORTS_DIR = 'output/reports'
