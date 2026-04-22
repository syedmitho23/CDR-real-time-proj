# Quick Reference Card - CDR Analysis System

## 🚀 Getting Started (5 Minutes)

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Create database
mysql -u root -p < database.sql

# 3. Run application
python app.py

# 4. Open browser
# http://localhost:5000
```

---

## 👤 User Accounts

| Role | Email | Password |
|------|-------|----------|
| Admin/Test | test@example.com | test123 |
| Demo | demo@example.com | demo123 |
| (Create your own) | any@email.com | any password |

---

## 📁 Important Files

| File | What to do |
|------|-----------|
| `app.py` | **RUN THIS** - Main application |
| `database.sql` | Create database first |
| `requirements.txt` | Install: `pip install -r requirements.txt` |
| `sample_cdr.csv` | Upload in the app for testing |
| `SETUP_GUIDE.md` | Read for quick start |
| `README.md` | Read for full documentation |

---

## 🌐 URLs

| Page | URL |
|------|-----|
| Home | http://localhost:5000 |
| Login | http://localhost:5000/login |
| Register | http://localhost:5000/register |
| Dashboard | http://localhost:5000/dashboard |
| Upload | http://localhost:5000/upload |
| Analysis | http://localhost:5000/analysis |

---

## 📊 CSV Format Required

```
phone_number,duration,cost,call_date
03001234567,120,5.50,2024-01-15 10:30:00
```

**Headers must be exactly**: phone_number, duration, cost, call_date

---

## 🔑 API Endpoints

### Auth
```
POST   /api/register    - Create account
POST   /api/login       - Login
GET    /logout          - Logout
```

### Files
```
GET    /api/files       - List files
POST   /api/upload      - Upload file
GET    /api/networks    - Get networks
```

### Records (CRUD)
```
GET    /api/cdr-records             - List (paginated)
GET    /api/cdr-records/<id>        - Get one
PUT    /api/cdr-records/<id>        - Update
DELETE /api/cdr-records/<id>        - Delete
```

### Analysis
```
POST   /api/analyze/<file_id>           - Run analysis
GET    /api/analysis-results/<file_id>  - Get results
GET    /api/dashboard-stats             - Get stats
```

---

## 💾 Database Tables

| Table | Purpose |
|-------|---------|
| users | User accounts |
| networks | Telecom networks (Mobilink, Zong, Telenor, Ufone) |
| uploaded_files | File tracking |
| cdr_records | Call records |
| analysis_results | Regression analysis results |
| call_summary | Summary statistics |

---

## 🔧 Configuration Changes

### Database Credentials
Edit `app.py` lines 18-24:
```python
db_config = {
    'host': 'localhost',
    'user': 'root',          # Change here
    'password': '',          # Add password here
    'database': 'cdr_analysis_system'
}
```

### Change Port
Edit `app.py` line 230:
```python
app.run(debug=True, host='localhost', port=5001)  # Change 5000 to 5001
```

### Change Secret Key
Edit `app.py` line 8:
```python
app.secret_key = 'your-new-secret-key'  # For production
```

---

## 📈 Regression Analysis

### What It Shows
```
Cost = (Coefficient × Duration) + Intercept

Example: Cost = 0.0412 × Duration + 0.95

Means: $0.0412 per second + $0.95 base cost
```

### Using Cost Calculator
1. Go to Analysis page
2. Run analysis on a file
3. Enter duration in calculator
4. See predicted cost

---

## 🐛 Quick Troubleshooting

| Problem | Solution |
|---------|----------|
| "Can't connect to MySQL" | Start MySQL server, check credentials |
| "Module not found" | Run `pip install -r requirements.txt` |
| "Port already in use" | Change port in app.py line 230 |
| "CSV upload fails" | Check headers: phone_number,duration,cost,call_date |
| "Login doesn't work" | Register new account first |

---

## 📱 Testing the App

```bash
# Automated test (requires app running)
python test_api.py

# Manual test
1. Visit http://localhost:5000
2. Click Register
3. Create account
4. Login
5. Click Upload
6. Upload sample_cdr.csv
7. View Dashboard
8. Run Analysis
```

---

## 🎯 Common Tasks

### Upload Data
1. Click "Upload" in navbar
2. Select network
3. Choose CSV file
4. Click "Upload File"

### View Records
1. Click "Dashboard"
2. See CDR records in table
3. Edit: Click "Edit" button
4. Delete: Click "Delete" button
5. Navigate pages with buttons

### Run Analysis
1. Click "Analysis"
2. Select file dropdown
3. Click "Run Analysis"
4. See results and equation
5. Use calculator for predictions

---

## 🔐 Security Checklist

- [ ] Change `app.secret_key` in production
- [ ] Use strong MySQL password
- [ ] Enable HTTPS in production
- [ ] Set `debug=False` in production
- [ ] Backup database regularly
- [ ] Keep dependencies updated

---

## 📚 Documentation Files

| File | Content |
|------|---------|
| README.md | Full documentation (350 lines) |
| SETUP_GUIDE.md | Quick start (150 lines) |
| API_DOCUMENTATION.md | API reference (350 lines) |
| PROJECT_SUMMARY.md | Project overview (300 lines) |
| FILE_MANIFEST.md | Complete file listing (250 lines) |

---

## 🚨 Common Error Messages

```
"Connection refused"
→ MySQL not running. Start it first.

"Module 'flask' not found"
→ Run: pip install -r requirements.txt

"Address already in use"
→ Change port in app.py or close other app.

"Access denied for user 'root'"
→ Check database password in app.py

"CSV file must have headers and data"
→ Make sure CSV has headers row.

"Invalid credentials"
→ Register account first, then login.
```

---

## 💡 Tips & Tricks

- **Bulk Edit**: Edit one record cost, will update totals
- **Pagination**: Use buttons at bottom to view pages
- **Cost Prediction**: Use calculator for any duration
- **Sample Data**: Use sample_cdr.csv for quick testing
- **Mobile View**: App is responsive, works on phones
- **Dark Text**: Use admin account for production

---

## 🎓 Learning Path

1. **Start**: Read SETUP_GUIDE.md (5 min)
2. **Explore**: Register and upload sample data
3. **Learn**: Run regression analysis
4. **Reference**: Check API_DOCUMENTATION.md
5. **Deep Dive**: Read README.md for full details
6. **Code**: Review app.py for implementation

---

## 📞 Need Help?

1. Check **SETUP_GUIDE.md** for quick answers
2. See **README.md** for detailed help
3. Run **test_api.py** to verify endpoints
4. Check Flask console for error messages
5. Review code comments in app.py

---

## ⚡ Performance Tips

- Database has indexes on phone_number and network_name
- Pagination limits records to 10 per page
- Regression uses scikit-learn (optimized)
- CSS/JS are minified in production

---

## 🌟 Features Highlight

✅ Complete CRUD operations  
✅ Linear regression analysis  
✅ Secure authentication  
✅ Responsive design  
✅ CSV import  
✅ Cost prediction  
✅ Pagination  
✅ Error handling  

---

## 📋 Checklist

- [ ] Python installed (3.8+)
- [ ] MySQL installed and running
- [ ] requirements.txt installed
- [ ] database.sql executed
- [ ] app.py configured (database credentials)
- [ ] Flask app running (python app.py)
- [ ] Browser opened (http://localhost:5000)
- [ ] Account created and logged in

---

**Quick Start**: Follow the 5-minute setup in SETUP_GUIDE.md  
**Need Details?**: Check README.md or API_DOCUMENTATION.md  
**Test API?**: Run `python test_api.py` (app must be running)  

**Status**: ✅ Ready to Use!
