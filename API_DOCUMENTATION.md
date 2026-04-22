# API Documentation - CDR Analysis System

## Base URL
```
http://localhost:5000
```

## Authentication

All endpoints except `/api/register` and `/api/login` require a user to be logged in. The session is maintained through Flask sessions.

---

## User Authentication Endpoints

### Register User
```
POST /api/register
Content-Type: application/json

{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123"
}
```

**Success Response (201):**
```json
{
  "success": true,
  "message": "Registration successful"
}
```

**Error Response (400):**
```json
{
  "success": false,
  "message": "Email already exists"
}
```

---

### Login User
```
POST /api/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "password123"
}
```

**Success Response (200):**
```json
{
  "success": true,
  "message": "Login successful"
}
```

**Error Response (401):**
```json
{
  "success": false,
  "message": "Invalid credentials"
}
```

---

### Logout User
```
GET /logout
```

---

## Network Endpoints

### Get All Networks
```
GET /api/networks
```

**Response (200):**
```json
[
  {
    "id": 1,
    "name": "Mobilink"
  },
  {
    "id": 2,
    "name": "Zong"
  },
  {
    "id": 3,
    "name": "Telenor"
  },
  {
    "id": 4,
    "name": "Ufone"
  }
]
```

---

## File Management Endpoints

### Upload CDR File
```
POST /api/upload
Content-Type: multipart/form-data

Parameters:
- file: CSV file (required)
- network_id: Integer network ID (required)
```

**Response (201):**
```json
{
  "success": true,
  "message": "File uploaded successfully",
  "file_id": 1,
  "total_calls": 100,
  "total_duration": 12500,
  "total_cost": 625.50
}
```

**CSV Format Required:**
```
phone_number,duration,cost,call_date
03001234567,120,5.50,2024-01-15 10:30:00
03009876543,180,8.25,2024-01-15 11:45:00
```

---

### Get User's Uploaded Files
```
GET /api/files
```

**Response (200):**
```json
[
  {
    "file_id": 1,
    "file_name": "sample_cdr.csv",
    "network_name": "Mobilink",
    "upload_date": "2024-01-15 10:30:00"
  }
]
```

---

## CDR Records Endpoints

### Get All CDR Records (Paginated)
```
GET /api/cdr-records?page=1
```

**Response (200):**
```json
{
  "records": [
    {
      "record_id": 1,
      "phone_number": "03001234567",
      "duration": 120,
      "cost": 5.50,
      "call_date": "2024-01-15 10:30:00",
      "file_name": "sample_cdr.csv"
    }
  ],
  "total": 100,
  "pages": 10,
  "current_page": 1
}
```

---

### Get Specific CDR Record
```
GET /api/cdr-records/<record_id>
```

**Response (200):**
```json
{
  "record_id": 1,
  "phone_number": "03001234567",
  "duration": 120,
  "cost": 5.50,
  "call_date": "2024-01-15 10:30:00",
  "file_name": "sample_cdr.csv"
}
```

---

### Update CDR Record
```
PUT /api/cdr-records/<record_id>
Content-Type: application/json

{
  "phone_number": "03001234567",
  "duration": 150,
  "cost": 6.50,
  "call_date": "2024-01-15 10:30:00"
}
```

**Response (200):**
```json
{
  "success": true,
  "message": "Record updated"
}
```

---

### Delete CDR Record
```
DELETE /api/cdr-records/<record_id>
```

**Response (200):**
```json
{
  "success": true,
  "message": "Record deleted"
}
```

---

## Analysis Endpoints

### Run Regression Analysis
```
POST /api/analyze/<file_id>
```

**Response (200):**
```json
{
  "success": true,
  "prediction": 5.87,
  "coefficient": 0.0412,
  "intercept": 0.95,
  "r_squared": 0.9876,
  "equation": "Cost = 0.0412 × Duration + 0.95"
}
```

**Interpretation:**
- `prediction`: Predicted cost for 100 seconds of call
- `coefficient`: Cost per second of duration
- `intercept`: Base cost
- `r_squared`: Model fit quality (0-1, higher is better)
- `equation`: Linear regression equation

---

### Get Analysis Results
```
GET /api/analysis-results/<file_id>
```

**Response (200):**
```json
{
  "result_id": 1,
  "prediction": 5.87,
  "coefficient": 0.0412,
  "intercept": 0.95,
  "created_at": "2024-01-15 11:30:00",
  "equation": "Cost = 0.0412 × Duration + 0.95"
}
```

---

## Dashboard Endpoints

### Get Dashboard Statistics
```
GET /api/dashboard-stats
```

**Response (200):**
```json
{
  "total_files": 5,
  "total_records": 500,
  "total_cost": 2500.50,
  "total_duration": 60000
}
```

---

## Error Handling

All errors return appropriate HTTP status codes:

| Status | Meaning |
|--------|---------|
| 200 | Success |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 404 | Not Found |
| 500 | Server Error |

**Error Response Format:**
```json
{
  "success": false,
  "message": "Error description",
  "error": "Error details"
}
```

---

## Rate Limiting

No rate limiting implemented (development version). Add in production for security.

---

## Examples Using cURL

### Register
```bash
curl -X POST http://localhost:5000/api/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Login
```bash
curl -X POST http://localhost:5000/api/login \
  -H "Content-Type: application/json" \
  -c cookies.txt \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Get Networks
```bash
curl -X GET http://localhost:5000/api/networks \
  -b cookies.txt
```

### Upload File
```bash
curl -X POST http://localhost:5000/api/upload \
  -b cookies.txt \
  -F "file=@sample_cdr.csv" \
  -F "network_id=1"
```

### Get CDR Records
```bash
curl -X GET "http://localhost:5000/api/cdr-records?page=1" \
  -b cookies.txt
```

### Run Analysis
```bash
curl -X POST http://localhost:5000/api/analyze/1 \
  -b cookies.txt
```

---

## Examples Using Python

```python
import requests

BASE_URL = 'http://localhost:5000'
session = requests.Session()

# Register
response = session.post(f'{BASE_URL}/api/register', json={
    'name': 'John Doe',
    'email': 'john@example.com',
    'password': 'password123'
})

# Login
response = session.post(f'{BASE_URL}/api/login', json={
    'email': 'john@example.com',
    'password': 'password123'
})

# Get networks
networks = session.get(f'{BASE_URL}/api/networks').json()

# Upload file
with open('sample_cdr.csv', 'rb') as f:
    files = {'file': f}
    data = {'network_id': '1'}
    response = session.post(f'{BASE_URL}/api/upload', files=files, data=data)

# Get records
records = session.get(f'{BASE_URL}/api/cdr-records?page=1').json()

# Run analysis
analysis = session.post(f'{BASE_URL}/api/analyze/1').json()
```

---

## Examples Using JavaScript

```javascript
const BASE_URL = 'http://localhost:5000';

// Register
fetch(`${BASE_URL}/api/register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
        name: 'John Doe',
        email: 'john@example.com',
        password: 'password123'
    })
}).then(r => r.json()).then(data => console.log(data));

// Login
fetch(`${BASE_URL}/api/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    credentials: 'include',
    body: JSON.stringify({
        email: 'john@example.com',
        password: 'password123'
    })
}).then(r => r.json()).then(data => console.log(data));

// Get networks
fetch(`${BASE_URL}/api/networks`, {
    credentials: 'include'
}).then(r => r.json()).then(data => console.log(data));

// Get records
fetch(`${BASE_URL}/api/cdr-records?page=1`, {
    credentials: 'include'
}).then(r => r.json()).then(data => console.log(data));

// Run analysis
fetch(`${BASE_URL}/api/analyze/1`, {
    method: 'POST',
    credentials: 'include'
}).then(r => r.json()).then(data => console.log(data));
```

---

**API Version**: 1.0  
**Last Updated**: January 2024
