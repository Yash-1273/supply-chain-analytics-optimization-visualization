# How to Generate Visualization Images

Follow these steps to generate all the visualization images for your README:

## Step 1: Install Python Dependencies

Open your terminal/command prompt and run:

```bash
pip install -r requirements.txt
```

This will install all required packages (pandas, matplotlib, seaborn, plotly, mysql-connector, etc.)

## Step 2: Set Up MySQL Database

1. **Make sure MySQL is running** on your computer
2. **Import the database schema**:
   - Open MySQL Workbench or command line
   - Run: `source supply_db.sql;`
   - Or execute the SQL file in your MySQL client

3. **Verify database exists**:
   ```sql
   USE supply_db;
   SHOW TABLES;
   ```
   You should see tables: orders, customer_info, product_info, ordered_items, department, category

## Step 3: Configure Database Connection

1. **Open `config.py`** in a text editor
2. **Update your MySQL credentials**:
   ```python
   DB_CONFIG = {
       'host': 'localhost',
       'user': 'root',        # Your MySQL username
       'password': 'yourpass', # Your MySQL password (leave empty if no password)
       'database': 'supply_db',
       'port': 3306
   }
   ```

## Step 4: Test Database Connection (Optional)

Run this quick test to verify connection:

```bash
python test_connection.py
```

(We'll create this file for you)

## Step 5: Generate All Visualizations

Run the main analytics script:

```bash
python supply_chain_analytics.py
```

This will:
- ✅ Connect to your database
- ✅ Load all data
- ✅ Generate 15+ visualization charts
- ✅ Save all images to `output/charts/` folder
- ✅ Create summary reports

## Step 6: Verify Images Were Created

Check the `output/charts/` folder. You should see:
- `1_transaction_types_bar.png`
- `1_transaction_types_pie.png`
- `2_top_customers.png`
- `3_shipping_department_heatmap.png`
- `3_shipping_department_bar.png`
- `4_shipment_compliance.png`
- `4_delayed_orders.png`
- `4_compliance_pie.png`
- `5_cancellation_by_state.png`
- `5_cancelled_vs_total.png`
- `6_sales_trends.png`
- `7_top_products.png`
- And HTML interactive charts

## Step 7: View Images in README

Once the images are generated, they will automatically appear in your README.md file!

## Troubleshooting

### Error: "Module not found"
- Run: `pip install -r requirements.txt`

### Error: "Can't connect to MySQL server"
- Check MySQL is running: `mysql -u root -p`
- Verify credentials in `config.py`
- Ensure database `supply_db` exists

### Error: "No module named 'database_connection'"
- Make sure you're in the project root directory
- Run: `cd Enhancing-Supply-Chain-Efficiency-through-Data-Optimization-main`

### Images not appearing in README
- Check that images exist in `output/charts/` folder
- Verify image paths in README.md match actual file names
- Make sure you're viewing README.md in a markdown viewer that supports images

## Quick Command Summary

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure database (edit config.py manually)

# 3. Generate all visualizations
python supply_chain_analytics.py

# 4. Check output
ls output/charts/  # On Linux/Mac
dir output\charts  # On Windows
```

That's it! Your visualization images will be ready! 🎉
