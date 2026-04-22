# Installation & Startup Checklist - CDR Analysis System

## ✅ Pre-Installation Requirements

- [ ] Python 3.8 or higher installed (`python --version`)
- [ ] MySQL Server installed and running
- [ ] Git (optional, for version control)
- [ ] Text editor or IDE (VS Code, PyCharm, etc.)
- [ ] Internet connection (to download packages)

---

## 📥 Installation Steps (In Order)

### Step 1: Verify Prerequisites ✅

```bash
# Check Python version
python --version
# Should show: Python 3.8.0 or higher

# Check MySQL is running
mysql --version
# Should show MySQL version

# Verify MySQL access
mysql -u root -p
# Enter password, if successful, you should see: mysql>
# Type: exit
```

---

### Step 2: Create Database ✅

**Option A: Using command line**
```bash
cd c:\Users\Bs Comp\Desktop\bitsphile_real_task
mysql -u root -p < database.sql
# Enter your MySQL password
# Should see: "Query OK" messages
```

**Option B: Using MySQL Workbench or MySQL CLI**
```sql
-- Copy the contents of database.sql
-- Paste and execute in MySQL client
-- Should see success messages
```

**Option C: Manual creation**
```sql
-- If above doesn't work, manually create:
CREATE DATABASE cdr_analysis_system;
USE cdr_analysis_system;
-- Then copy-paste rest of database.sql contents
```

**Verify Database Creation:**
```bash
mysql -u root -p
mysql> SHOW DATABASES;
# You should see: cdr_analysis_system
mysql> USE cdr_analysis_system;
mysql> SHOW TABLES;
# You should see 6 tables
mysql> exit
```

---

### Step 3: Install Python Dependencies ✅

```bash
# Navigate to project folder
cd c:\Users\Bs Comp\Desktop\bitsphile_real_task

# Install all packages
pip install -r requirements.txt

# Verify installation
pip list
# You should see:
# - Flask==2.3.0
# - mysql-connector-python==8.0.33
# - scikit-learn==1.2.2
# - numpy==1.24.3
# - pandas==2.0.2
# - python-dotenv==1.0.0
# - Werkzeug==2.3.0
```

**If errors occur:**
```bash
# Upgrade pip first
python -m pip install --upgrade pip

# Then try again
pip install -r requirements.txt

# If still issues, install one by one:
pip install Flask==2.3.0
pip install mysql-connector-python==8.0.33
pip install scikit-learn==1.2.2
# ... etc
```

---

### Step 4: Update Configuration (If Needed) ✅

**Edit `app.py` if your MySQL setup is different:**

```python
# Line 18-24 in app.py
db_config = {
    'host': 'localhost',      # Usually 'localhost'
    'user': 'root',           # Your MySQL username
    'password': '',           # Your MySQL password (empty if none)
    'database': 'cdr_analysis_system'  # Don't change this
}
```

**Common configurations:**

| Setup | host | user | password |
|-------|------|------|----------|
| Local default | localhost | root | (blank) |
| With password | localhost | root | your_password |
| Remote MySQL | 192.168.1.100 | root | your_password |
| Docker | mysql | root | your_password |

---

### Step 5: Start the Application ✅

```bash
# Make sure you're in the project directory
cd c:\Users\Bs Comp\Desktop\bitsphile_real_task

# Run the Flask application
python app.py

# You should see output like:
# * Serving Flask app 'app'
# * Debug mode: on
# * Running on http://127.0.0.1:5000
# Press CTRL+C to quit
```

**If port 5000 is already in use:**
```bash
# Change port in app.py line 230
# From: app.run(debug=True, host='localhost', port=5000)
# To:   app.run(debug=True, host='localhost', port=5001)

# Then run again
python app.py
# Now access at http://localhost:5001
```

---

### Step 6: Access in Browser ✅

1. **Open your web browser** (Chrome, Firefox, Edge, Safari)

2. **Go to**: `http://localhost:5000`

3. **You should see**: The login page

4. **If you see**: Error or blank page
   - Check Flask console for error messages
   - Verify MySQL is running
   - Check database credentials in app.py
   - Try port 5001 if 5000 is used

---

## 🧪 Post-Installation Testing

### Test 1: Register New Account ✅
```
1. Click "Register here" link
2. Enter:
   - Name: Test User
   - Email: test@example.com
   - Password: test123
3. Click "Register"
4. See success message
5. Should redirect to login
```

### Test 2: Login ✅
```
1. Enter email: test@example.com
2. Enter password: test123
3. Click "Login"
4. Should see Dashboard
```

### Test 3: Upload Sample Data ✅
```
1. Click "Upload" in navbar
2. Select Network: "Mobilink"
3. Click "Choose File"
4. Select: sample_cdr.csv (in project folder)
5. Click "Upload File"
6. See success with statistics
```

### Test 4: View Dashboard ✅
```
1. Click "Dashboard" in navbar
2. See statistics cards (files, records, cost, duration)
3. See table with CDR records
4. Can see pagination at bottom
```

### Test 5: Run Analysis ✅
```
1. Click "Analysis" in navbar
2. Select file from dropdown
3. Click "Run Analysis"
4. See regression results:
   - Equation
   - Coefficient
   - Intercept
   - Prediction
5. Test cost calculator
```

### Test 6: CRUD Operations ✅
```
1. Go to Dashboard
2. Edit: Click "Edit" button, modify cost
3. Delete: Click "Delete" button, confirm
4. Verify changes appear immediately
```

---

## 📊 Verify Complete Installation

Run the API test script:

```bash
# Make sure Flask app is still running in another terminal

# In a new terminal, run:
cd c:\Users\Bs Comp\Desktop\bitsphile_real_task
python test_api.py

# You should see:
# ✅ Registration test passed
# ✅ Login successful
# ✅ Networks retrieved
# ✅ Dashboard stats loaded
# ✅ Files listed
# ✅ CDR records retrieved
# ✅ All tests completed!
```

---

## 🔍 Troubleshooting Checklist

### MySQL Connection Error

```
Error: Connection refused
```

**Solutions:**
- [ ] Is MySQL running? Start MySQL
- [ ] Check MySQL is on port 3306: `netstat -an | findstr :3306`
- [ ] Verify credentials in app.py
- [ ] Test connection: `mysql -u root -p`

### Module Not Found Error

```
Error: ModuleNotFoundError: No module named 'flask'
```

**Solutions:**
- [ ] Run: `pip install -r requirements.txt`
- [ ] Check Python version: `python --version` (should be 3.8+)
- [ ] Try: `python -m pip install --upgrade pip`
- [ ] Install individually: `pip install Flask==2.3.0`

### Port Already in Use

```
Error: Address already in use
```

**Solutions:**
- [ ] Change port in app.py line 230 (5000 → 5001)
- [ ] Or kill process: `taskkill /PID <process_id> /F`
- [ ] Find process: `netstat -ano | findstr :5000`

### Database Not Found

```
Error: Unknown database 'cdr_analysis_system'
```

**Solutions:**
- [ ] Run: `mysql -u root -p < database.sql`
- [ ] Verify: `mysql -u root -p -e "SHOW DATABASES;"`
- [ ] Check database.sql file exists in project folder
- [ ] Create manually if needed (see Step 2)

### CSV Upload Fails

```
Error: CSV file must have headers and data
```

**Solutions:**
- [ ] Check CSV headers are exactly: `phone_number,duration,cost,call_date`
- [ ] Ensure CSV has data rows (not just headers)
- [ ] Use sample_cdr.csv as reference
- [ ] Try uploading sample_cdr.csv first

### Browser Shows "Cannot Connect"

```
Error: http://localhost:5000 cannot be reached
```

**Solutions:**
- [ ] Is Flask running? Check terminal output
- [ ] Is Flask on correct port? Check console
- [ ] Try: `http://localhost:5001` (if port changed)
- [ ] Restart Flask app: Press Ctrl+C, then `python app.py`

---

## 🎯 Success Indicators

When installation is complete, you should see:

✅ **Flask Console Shows:**
```
* Running on http://127.0.0.1:5000
* Debug mode: on
```

✅ **Browser Shows:**
- Login page with gradient background
- Responsive design (works on mobile too)

✅ **After Login, You See:**
- Dashboard with statistics
- Navigation menu (Dashboard, Upload, Analysis, Logout)
- CDR records table

✅ **After Upload, You See:**
- File in uploaded files list
- Records in dashboard table
- Statistics updated

✅ **After Analysis, You See:**
- Regression equation
- Cost predictions
- Model accuracy (R²)

---

## 🚀 You're Ready!

Once all checks pass, you have a fully functional CDR Analysis System!

**Next Steps:**
1. Explore the application
2. Upload more CSV files
3. Run analysis on different datasets
4. Read API_DOCUMENTATION.md for advanced usage
5. Customize as needed (colors, fields, etc.)

---

## 📞 Quick Support

| Issue | Quick Fix |
|-------|-----------|
| App won't start | Check Flask console errors |
| Can't login | Register account first |
| Upload fails | Check CSV headers |
| Analysis error | Need at least 2 records |
| Page looks wrong | Hard refresh: Ctrl+Shift+R |
| Port issue | Change port in app.py line 230 |

---

## 📁 File Locations Reference

| File/Folder | Full Path |
|------------|-----------|
| Project folder | c:\Users\Bs Comp\Desktop\bitsphile_real_task\ |
| Main app | ...\\app.py |
| Database schema | ...\\database.sql |
| Templates | ...\\templates\\ |
| Static files | ...\\static\\ |
| Sample data | ...\\sample_cdr.csv |

---

## ⏱️ Time Estimates

| Task | Time |
|------|------|
| Install Python packages | 2-5 min |
| Create database | 1 min |
| Update config | 2 min |
| Start Flask app | 1 min |
| Register & test | 5 min |
| **Total** | **~15-20 min** |

---

## 🎓 Learning Resources in Project

| File | What You'll Learn |
|------|-------------------|
| QUICK_REFERENCE.md | Common commands & APIs |
| SETUP_GUIDE.md | Quick start (5 min) |
| README.md | Full documentation |
| API_DOCUMENTATION.md | All endpoints |
| app.py | Python Flask implementation |
| templates/*.html | HTML structure |
| static/css/style.css | Responsive design |
| static/js/main.js | Frontend JavaScript |

---

## ✨ Final Checklist

- [ ] Python installed (3.8+)
- [ ] MySQL running
- [ ] Database created (`cdr_analysis_system`)
- [ ] Dependencies installed
- [ ] Configuration updated
- [ ] Flask app started
- [ ] Browser accessing http://localhost:5000
- [ ] Account created
- [ ] Sample data uploaded
- [ ] Analysis working
- [ ] All tests passing

---

**Status**: Ready for Development/Deployment  
**Version**: 1.0  
**Last Updated**: January 2024

🎉 **Congratulations! Your CDR Analysis System is ready to use!** 🎉
