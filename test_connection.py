"""
Quick test script to verify database connection
Run this before running the full analytics script
"""

from database_connection import get_db_connection

print("="*60)
print("Testing Database Connection...")
print("="*60)

# Try to connect
db = get_db_connection()

if db:
    print("\n✓ Connection successful!")
    
    # Test query
    try:
        result = db.execute_query("SELECT COUNT(*) as count FROM orders")
        if result is not None and len(result) > 0:
            print(f"✓ Database has {result.iloc[0]['count']} orders")
            print("\n✓ Database is ready! You can now run:")
            print("   python supply_chain_analytics.py")
        else:
            print("⚠ Database connected but no data found")
            print("   Make sure you've imported supply_db.sql")
    except Exception as e:
        print(f"✗ Error querying database: {e}")
        print("   Check that supply_db.sql has been imported")
    
    db.close()
else:
    print("\n✗ Connection failed!")
    print("\nPlease check:")
    print("1. MySQL server is running")
    print("2. Database credentials in config.py are correct")
    print("3. Database 'supply_db' exists")
    print("\nTo create the database:")
    print("   mysql -u root -p < supply_db.sql")
    print("   OR")
    print("   source supply_db.sql; (in MySQL client)")
