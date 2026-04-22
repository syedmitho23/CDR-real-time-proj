# Quick Start Guide - CDR Analysis System

## 🚀 Get Started in 5 Minutes

### Step 1: Install Python Dependencies
```bash
cd c:\Users\Bs Comp\Desktop\bitsphile_real_task
pip install -r requirements.txt
```

### Step 2: Setup Database

Open MySQL and run:
```sql
source database.sql;
```

Or from command line:
```bash
mysql -u root -p < database.sql
```

### Step 3: Update Database Credentials (if needed)

Edit `app.py` line 18-24:
```python
db_config = {
    'host': 'localhost',
    'user': 'root',           # Change if your MySQL user is different
    'password': '',           # Add your MySQL password if you have one
    'database': 'cdr_analysis_system'
}
```

### Step 4: Run the Application

```bash
python app.py
```

Output should show:
```
 * Running on http://localhost:5000
 * Debug mode: on
```

### Step 5: Access the Application

Open browser and go to: **http://localhost:5000**

---

## 📋 First Test Run

1. **Register Account**
   - Go to http://localhost:5000/register
   - Email: test@example.com
   - Password: test123

2. **Login**
   - Enter your credentials
   - You'll see the Dashboard

3. **Upload Sample Data**
   - Click "Upload" in navbar
   - Select Network: "Mobilink"
   - Upload file: `sample_cdr.csv` (included in project)
   - Click "Upload File"

4. **View Data**
   - Go to Dashboard
   - See your CDR records with pagination
   - Edit or delete individual records

5. **Run Analysis**
   - Click "Analysis" in navbar
   - Select your uploaded file
   - Click "Run Analysis"
   - See regression results and predictions

---

## 📊 Understanding Regression Analysis

When you run analysis, you get:

- **Equation**: `Cost = a × Duration + b`
  - Example: `Cost = 0.0412 × Duration + 0.85`
  
- **Coefficient (slope)**: How much cost increases per second
  - Example: 0.0412 = $0.0412 per second = $2.47 per minute
  
- **Intercept**: Base cost regardless of duration
  - Example: 0.85 = $0.85 minimum charge
  
- **R-squared**: How well the equation fits the data
  - Range: 0 to 1 (1.0 = perfect fit)

---

## 🛠️ Troubleshooting

### Error: "No module named 'flask'"
```bash
pip install Flask==2.3.0
```

### Error: "MySQL connection failed"
1. Ensure MySQL is running
2. Check username/password in `app.py`
3. Verify database was created: `SHOW DATABASES;`

### Error: "Port 5000 already in use"
Change port in `app.py` line 230:
```python
app.run(debug=True, host='localhost', port=5001)
```
Then access: http://localhost:5001

### CSV Upload Error: "Duplicate columns"
Ensure CSV has exactly these headers:
```
phone_number,duration,cost,call_date
```

---

## 📁 Project Structure

```
cdr_analysis_system/
├── app.py                    ← Main application (run this)
├── database.sql              ← Database schema
├── requirements.txt          ← Python packages
├── sample_cdr.csv            ← Test data
├── README.md                 ← Full documentation
├── SETUP_GUIDE.md            ← This file
├── templates/                ← HTML pages
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── upload.html
│   └── analysis.html
└── static/                   ← CSS & JavaScript
    ├── css/style.css
    └── js/main.js
```

---

## 💡 Key Features to Try

### 1. Dashboard
- View summary statistics
- See recent CDR records
- Edit/delete records with one click

### 2. Upload
- Add multiple files from different networks
- View upload history
- Get detailed summary of imported data

### 3. CRUD Operations
- **Create**: Upload new files
- **Read**: View all records with pagination
- **Update**: Edit duration/cost/date
- **Delete**: Remove specific records

### 4. Analysis
- Linear regression on duration vs cost
- Cost prediction calculator
- Model accuracy (R-squared)

---

## 🔒 Security Notes

For production deployment, change these:

1. **Secret Key** (line 8 in app.py):
   ```python
   app.secret_key = 'change-this-to-random-string'
   ```

2. **Database Password**:
   ```python
   'password': 'your-strong-password'
   ```

3. **Debug Mode** (line 230):
   ```python
   app.run(debug=False)  # Disable in production
   ```

---

## 📞 Support

**Common Issues:**

| Error | Solution |
|-------|----------|
| Connection refused | Start MySQL server |
| Module not found | Run `pip install -r requirements.txt` |
| Port in use | Change port in app.py line 230 |
| Access denied | Check MySQL credentials |

**Still having issues?** Check the full README.md for detailed troubleshooting.

---

**Version**: 1.0  
**Last Updated**: January 2024
