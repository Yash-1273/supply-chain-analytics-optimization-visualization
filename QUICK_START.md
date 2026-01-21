# Quick Start Guide

## 🚀 Quick Setup (5 minutes)

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 2: Set Up Database
1. Make sure MySQL is running
2. Import the database:
   ```sql
   source supply_db.sql;
   ```
   Or run it in MySQL Workbench/command line

### Step 3: Configure Database Connection
Edit `config.py` and update your MySQL credentials:
```python
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',        # Your MySQL username
    'password': 'yourpass', # Your MySQL password
    'database': 'supply_db',
    'port': 3306
}
```

### Step 4: Run Analysis
```bash
python supply_chain_analytics.py
```

That's it! All charts will be generated in `output/charts/` folder.

## 📊 What You'll Get

After running the script, you'll have:
- ✅ 15+ visualization charts (PNG + HTML interactive)
- ✅ Comprehensive analysis reports
- ✅ All insights saved automatically

## 🎯 Next Steps

1. **Review the charts** in `output/charts/`
2. **Open the Jupyter notebook** for interactive analysis:
   ```bash
   jupyter notebook Supply_Chain_Analysis.ipynb
   ```
3. **Add your own analysis** - modify `supply_chain_analytics.py` or create new functions

## 💡 Tips

- Charts are saved as both static (PNG) and interactive (HTML) formats
- You can open HTML files in any browser for interactive exploration
- All SQL queries from `Supply_chain_base.sql` are integrated into the analytics

## ❓ Troubleshooting

**Database connection error?**
- Check MySQL is running: `mysql -u root -p`
- Verify credentials in `config.py`
- Ensure database `supply_db` exists

**Missing packages?**
- Run: `pip install -r requirements.txt`

**Charts not generating?**
- Check `output/charts/` folder exists
- Ensure you have write permissions
