# CDR Analysis System

A complete web application for Call Detail Record (CDR) analysis with linear regression capabilities.

## Features

✅ **User Authentication**
- User registration and login
- Secure password hashing
- Session management

✅ **File Management**
- Upload CDR data in CSV format
- View uploaded files
- Multiple network support (Mobilink, Zong, Telenor, Ufone)

✅ **CRUD Operations**
- **Create**: Upload new CDR files and records
- **Read**: View all CDR records with pagination
- **Update**: Edit existing CDR records
- **Delete**: Remove CDR records

✅ **Data Analysis**
- Linear regression analysis on call duration vs cost
- Regression equation generation
- Cost prediction for any duration
- R-squared calculation for model accuracy

✅ **Dashboard**
- Real-time statistics
- Total files, records, cost, and duration summaries
- Recent calls overview

## Technologies

- **Backend**: Python Flask
- **Frontend**: HTML, CSS, JavaScript
- **Database**: MySQL
- **Machine Learning**: scikit-learn (Linear Regression)
- **Data Processing**: pandas, numpy

## Installation

### 1. Prerequisites
- Python 3.8+
- MySQL Server
- Git (optional)

### 2. Database Setup

Create the database using the provided `database.sql` file:

```bash
mysql -u root -p < database.sql
```

Or in MySQL client:
```sql
source database.sql
```

### 3. Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configuration

Edit `app.py` and update the database configuration:

```python
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'your_password',  # Change if needed
    'database': 'cdr_analysis_system'
}
```

### 5. Run the Application

```bash
python app.py
```

The application will be available at: `http://localhost:5000`

## Usage

### 1. Register a New Account
- Navigate to http://localhost:5000/register
- Enter name, email, and password
- Click Register

### 2. Login
- Enter your credentials
- You'll be redirected to the dashboard

### 3. Upload CDR Data

**CSV Format Required:**
```
phone_number,duration,cost,call_date
03001234567,120,5.50,2024-01-15 10:30:00
03009876543,180,8.25,2024-01-15 11:45:00
03005555555,90,4.20,2024-01-15 14:20:00
```

**Steps:**
1. Click "Upload" in the navigation
2. Select a network (Mobilink, Zong, Telenor, Ufone)
3. Choose a CSV file
4. Click "Upload File"

### 4. View and Manage Records

- Go to Dashboard to see all your CDR records
- Edit record details using the "Edit" button
- Delete records using the "Delete" button
- Navigate through pages using pagination

### 5. Perform Regression Analysis

1. Click "Analysis" in the navigation
2. Select a file from the dropdown
3. Click "Run Analysis"
4. View results including:
   - Regression equation
   - Cost per second (coefficient)
   - Base cost (intercept)
   - Predicted cost for 100 seconds
5. Use the Cost Calculator to predict costs for any duration

## API Endpoints

### Authentication
- `POST /api/register` - Register new user
- `POST /api/login` - Login user
- `GET /logout` - Logout user

### Files
- `GET /api/files` - Get user's uploaded files
- `POST /api/upload` - Upload new CDR file
- `GET /api/networks` - Get available networks

### CDR Records
- `GET /api/cdr-records` - Get all records (paginated)
- `GET /api/cdr-records/<id>` - Get specific record
- `PUT /api/cdr-records/<id>` - Update record
- `DELETE /api/cdr-records/<id>` - Delete record

### Analysis
- `POST /api/analyze/<file_id>` - Run regression analysis
- `GET /api/analysis-results/<file_id>` - Get analysis results
- `GET /api/dashboard-stats` - Get dashboard statistics

## File Structure

```
bitsphile_real_task/
├── app.py                      # Main Flask application
├── database.sql               # Database schema
├── requirements.txt           # Python dependencies
├── templates/
│   ├── base.html             # Base template
│   ├── login.html            # Login page
│   ├── register.html         # Registration page
│   ├── dashboard.html        # Dashboard page
│   ├── upload.html           # Upload page
│   └── analysis.html         # Analysis page
├── static/
│   ├── css/
│   │   └── style.css         # Main stylesheet
│   └── js/
│       └── main.js           # Main JavaScript
└── README.md                 # This file
```

## Sample CSV File

A sample CSV file (`sample_cdr.csv`) is included in the project directory. Upload it to test the system.

```csv
phone_number,duration,cost,call_date
03001234567,120,5.50,2024-01-15 10:30:00
03009876543,180,8.25,2024-01-15 11:45:00
03005555555,90,4.20,2024-01-15 14:20:00
03001111111,150,7.10,2024-01-15 15:45:00
03002222222,200,9.80,2024-01-15 16:20:00
03003333333,75,3.50,2024-01-16 09:30:00
03004444444,110,5.20,2024-01-16 10:15:00
03005555556,160,7.60,2024-01-16 11:30:00
03006666666,95,4.50,2024-01-16 12:45:00
03007777777,130,6.20,2024-01-16 14:00:00
```

## Regression Analysis Explanation

The system uses Linear Regression to establish a relationship between:
- **X-axis**: Call Duration (in seconds)
- **Y-axis**: Cost (in currency units)

The regression equation: **Cost = (coefficient × duration) + intercept**

### Interpretation:
- **Coefficient**: How much cost increases per second of duration
- **Intercept**: Base cost regardless of duration
- **R-squared**: How well the model fits the data (0-1, higher is better)

## Troubleshooting

### Database Connection Error
- Ensure MySQL is running
- Check database credentials in `app.py`
- Verify database `cdr_analysis_system` exists

### Import Errors
- Install missing packages: `pip install -r requirements.txt`
- Use Python 3.8+

### CSV Upload Issues
- Ensure CSV has headers: `phone_number,duration,cost,call_date`
- Check file encoding (UTF-8 recommended)
- Verify data format matches sample CSV

### Port Already in Use
Change port in `app.py`:
```python
app.run(debug=True, host='localhost', port=5001)
```

## Security Notes

⚠️ **Important**: 
- Change `app.secret_key` in production
- Use strong database passwords
- Enable HTTPS in production
- Add CSRF protection for production

## Future Enhancements

- [ ] Multiple regression analysis
- [ ] Data visualization charts
- [ ] Export analysis results to PDF
- [ ] Real-time data streaming
- [ ] Advanced filtering and search
- [ ] User roles and permissions
- [ ] Email notifications
- [ ] API documentation (Swagger)

## Support

For issues or questions, please check the code comments or database schema.

## License

This project is provided as-is for educational purposes.

---

**Created**: January 2024
**Version**: 1.0
