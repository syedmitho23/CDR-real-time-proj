import mysql.connector
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from sklearn.linear_model import LinearRegression
import numpy as np
import pandas as pd
import os
from datetime import datetime
from functools import wraps

app = Flask(__name__)
app.secret_key = 'your_secret_key_here_change_in_production'

# Database configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': '',  # Change if you have a password
    'database': 'cdr_analysis_system'
}

def init_database():
    """Initialize database if not exists"""
    try:
        # First create the database
        conn = mysql.connector.connect(
            host=db_config['host'],
            user=db_config['user'],
            password=db_config['password']
        )
        cursor = conn.cursor()
        
        # Read SQL file
        with open('database.sql', 'r') as f:
            sql_script = f.read()
        
        # Execute each statement
        for statement in sql_script.split(';'):
            statement = statement.strip()
            if statement:
                try:
                    cursor.execute(statement)
                except mysql.connector.Error as e:
                    # Ignore "already exists" errors
                    if 'already exists' not in str(e).lower():
                        pass
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("✅ Database initialized successfully")
        return True
    except Exception as e:
        print(f"⚠️  Database initialization: {str(e)}")
        return False

# Initialize database on startup
init_database()

def get_db_connection():
    """Create and return database connection"""
    return mysql.connector.connect(**db_config)

def login_required(f):
    """Decorator to check if user is logged in"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== Authentication Routes ====================

@app.route('/')
def index():
    """Home page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    """Register new user"""
    if request.method == 'POST':
        try:
            data = request.get_json()
            name = data.get('name', '').strip()
            email = data.get('email', '').strip()
            password = data.get('password', '')
            
            if not all([name, email, password]):
                return jsonify({'success': False, 'message': 'All fields required'}), 400
            
            if len(password) < 3:
                return jsonify({'success': False, 'message': 'Password must be at least 3 characters'}), 400
            
            conn = get_db_connection()
            cursor = conn.cursor()
            
            # Check if email already exists
            cursor.execute('SELECT user_id FROM users WHERE email = %s', (email,))
            if cursor.fetchone():
                cursor.close()
                conn.close()
                return jsonify({'success': False, 'message': 'Email already exists'}), 400
            
            hashed_password = generate_password_hash(password)
            cursor.execute(
                'INSERT INTO users (name, email, password) VALUES (%s, %s, %s)',
                (name, email, hashed_password)
            )
            conn.commit()
            cursor.close()
            conn.close()
            
            return jsonify({'success': True, 'message': 'Registration successful! Please login.'}), 201
        
        except mysql.connector.Error as err:
            print(f"Database error during registration: {err}")
            return jsonify({'success': False, 'message': f'Database error: {str(err)}'}), 500
        except Exception as err:
            print(f"Error during registration: {err}")
            return jsonify({'success': False, 'message': f'Error: {str(err)}'}), 500
    
    return render_template('register.html')

@app.route('/api/register', methods=['POST'])
def api_register():
    """API Register endpoint"""
    try:
        data = request.get_json()
        name = data.get('name', '').strip()
        email = data.get('email', '').strip()
        password = data.get('password', '')
        
        if not all([name, email, password]):
            return jsonify({'success': False, 'message': 'All fields required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        hashed_password = generate_password_hash(password)
        cursor.execute(
            'INSERT INTO users (name, email, password) VALUES (%s, %s, %s)',
            (name, email, hashed_password)
        )
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Registration successful'}), 201
    
    except mysql.connector.Error as err:
        if err.errno == 1062:
            return jsonify({'success': False, 'message': 'Email already exists'}), 400
        return jsonify({'success': False, 'message': f'Database error: {str(err)}'}), 500
    except Exception as err:
        return jsonify({'success': False, 'message': f'Error: {str(err)}'}), 500

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Login user"""
    if request.method == 'POST':
        try:
            data = request.get_json()
            email = data.get('email', '').strip()
            password = data.get('password', '')
            
            if not all([email, password]):
                return jsonify({'success': False, 'message': 'Email and password required'}), 400
            
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT user_id, password FROM users WHERE email = %s', (email,))
            result = cursor.fetchone()
            
            if result and check_password_hash(result[1], password):
                session['user_id'] = result[0]
                cursor.close()
                conn.close()
                return jsonify({'success': True, 'message': 'Login successful'}), 200
            
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'message': 'Invalid email or password'}), 401
        
        except mysql.connector.Error as err:
            print(f"Database error during login: {err}")
            return jsonify({'success': False, 'message': f'Database error: {str(err)}'}), 500
        except Exception as err:
            print(f"Error during login: {err}")
            return jsonify({'success': False, 'message': f'Error: {str(err)}'}), 500
    
    return render_template('login.html')

@app.route('/api/login', methods=['POST'])
def api_login():
    """API Login endpoint"""
    try:
        data = request.get_json()
        email = data.get('email', '').strip()
        password = data.get('password', '')
        
        if not all([email, password]):
            return jsonify({'success': False, 'message': 'Email and password required'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('SELECT user_id, password FROM users WHERE email = %s', (email,))
        result = cursor.fetchone()
        
        if result and check_password_hash(result[1], password):
            session['user_id'] = result[0]
            cursor.close()
            conn.close()
            return jsonify({'success': True, 'message': 'Login successful'}), 200
        
        cursor.close()
        conn.close()
        return jsonify({'success': False, 'message': 'Invalid credentials'}), 401
    
    except mysql.connector.Error as err:
        print(f"Database error: {err}")
        return jsonify({'success': False, 'message': f'Database error: {str(err)}'}), 500
    except Exception as err:
        return jsonify({'success': False, 'message': f'Error: {str(err)}'}), 500

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('login'))

# ==================== Dashboard Routes ====================

@app.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard"""
    return render_template('dashboard.html')

@app.route('/api/dashboard-stats')
@login_required
def get_dashboard_stats():
    """Get dashboard statistics"""
    user_id = session['user_id']
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get total files uploaded
        cursor.execute('SELECT COUNT(*) FROM uploaded_files WHERE user_id = %s', (user_id,))
        total_files = cursor.fetchone()[0]
        
        # Get total CDR records
        cursor.execute('''
            SELECT COUNT(*) FROM cdr_records cr
            JOIN uploaded_files uf ON cr.file_id = uf.file_id
            WHERE uf.user_id = %s
        ''', (user_id,))
        total_records = cursor.fetchone()[0]
        
        # Get total cost
        cursor.execute('''
            SELECT SUM(total_cost) FROM call_summary cs
            JOIN uploaded_files uf ON cs.file_id = uf.file_id
            WHERE uf.user_id = %s
        ''', (user_id,))
        total_cost = cursor.fetchone()[0] or 0
        
        # Get total duration
        cursor.execute('''
            SELECT SUM(total_duration) FROM call_summary cs
            JOIN uploaded_files uf ON cs.file_id = uf.file_id
            WHERE uf.user_id = %s
        ''', (user_id,))
        total_duration = cursor.fetchone()[0] or 0
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'total_files': total_files,
            'total_records': total_records,
            'total_cost': round(float(total_cost), 2),
            'total_duration': total_duration
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== File Upload Routes ====================

@app.route('/upload')
@login_required
def upload_page():
    """Upload page"""
    return render_template('upload.html')

@app.route('/api/networks')
@login_required
def get_networks():
    """Get list of networks"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT network_id, network_name FROM networks')
        networks = [{'id': row[0], 'name': row[1]} for row in cursor.fetchall()]
        cursor.close()
        conn.close()
        return jsonify(networks)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/upload', methods=['POST'])
@login_required
def upload_file():
    """Handle file upload"""
    user_id = session['user_id']
    
    if 'file' not in request.files or 'network_id' not in request.form:
        return jsonify({'success': False, 'message': 'File and network required'}), 400
    
    file = request.files['file']
    network_id = request.form.get('network_id')
    
    if file.filename == '':
        return jsonify({'success': False, 'message': 'No file selected'}), 400
    
    try:
        # Read CSV file
        content = file.read().decode('utf-8')
        lines = content.strip().split('\n')
        
        if len(lines) < 2:
            return jsonify({'success': False, 'message': 'CSV file must have headers and data'}), 400
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Insert file record
        cursor.execute(
            'INSERT INTO uploaded_files (user_id, network_id, file_name) VALUES (%s, %s, %s)',
            (user_id, network_id, file.filename)
        )
        file_id = cursor.lastrowid
        conn.commit()
        
        # Parse CSV and insert CDR records
        headers = lines[0].split(',')
        phone_idx = headers.index('phone_number')
        duration_idx = headers.index('duration')
        cost_idx = headers.index('cost')
        date_idx = headers.index('call_date')
        
        total_calls = 0
        total_duration = 0
        total_cost = 0
        
        for line in lines[1:]:
            if line.strip():
                parts = line.split(',')
                phone_number = parts[phone_idx].strip()
                duration = int(parts[duration_idx].strip())
                cost = float(parts[cost_idx].strip())
                call_date = parts[date_idx].strip()
                
                cursor.execute('''
                    INSERT INTO cdr_records (file_id, phone_number, duration, cost, call_date)
                    VALUES (%s, %s, %s, %s, %s)
                ''', (file_id, phone_number, duration, cost, call_date))
                
                total_calls += 1
                total_duration += duration
                total_cost += cost
        
        # Insert summary
        cursor.execute('''
            INSERT INTO call_summary (file_id, total_calls, total_duration, total_cost)
            VALUES (%s, %s, %s, %s)
        ''', (file_id, total_calls, total_duration, total_cost))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': 'File uploaded successfully',
            'file_id': file_id,
            'total_calls': total_calls,
            'total_duration': total_duration,
            'total_cost': round(total_cost, 2)
        }), 201
    
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

# ==================== CRUD Routes for CDR Records ====================

@app.route('/api/cdr-records')
@login_required
def get_cdr_records():
    """Get all CDR records for user"""
    user_id = session['user_id']
    page = request.args.get('page', 1, type=int)
    per_page = 10
    offset = (page - 1) * per_page
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get total count
        cursor.execute('''
            SELECT COUNT(*) FROM cdr_records cr
            JOIN uploaded_files uf ON cr.file_id = uf.file_id
            WHERE uf.user_id = %s
        ''', (user_id,))
        total = cursor.fetchone()[0]
        
        # Get paginated records
        cursor.execute('''
            SELECT cr.record_id, cr.phone_number, cr.duration, cr.cost, cr.call_date, uf.file_name
            FROM cdr_records cr
            JOIN uploaded_files uf ON cr.file_id = uf.file_id
            WHERE uf.user_id = %s
            ORDER BY cr.call_date DESC
            LIMIT %s OFFSET %s
        ''', (user_id, per_page, offset))
        
        records = []
        for row in cursor.fetchall():
            records.append({
                'record_id': row[0],
                'phone_number': row[1],
                'duration': row[2],
                'cost': row[3],
                'call_date': str(row[4]),
                'file_name': row[5]
            })
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'records': records,
            'total': total,
            'pages': (total + per_page - 1) // per_page,
            'current_page': page
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cdr-records/<int:record_id>', methods=['GET'])
@login_required
def get_cdr_record(record_id):
    """Get specific CDR record"""
    user_id = session['user_id']
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT cr.record_id, cr.phone_number, cr.duration, cr.cost, cr.call_date, uf.file_name
            FROM cdr_records cr
            JOIN uploaded_files uf ON cr.file_id = uf.file_id
            WHERE cr.record_id = %s AND uf.user_id = %s
        ''', (record_id, user_id))
        
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if result:
            return jsonify({
                'record_id': result[0],
                'phone_number': result[1],
                'duration': result[2],
                'cost': result[3],
                'call_date': str(result[4]),
                'file_name': result[5]
            })
        
        return jsonify({'error': 'Record not found'}), 404
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cdr-records/<int:record_id>', methods=['PUT'])
@login_required
def update_cdr_record(record_id):
    """Update CDR record"""
    user_id = session['user_id']
    data = request.get_json()
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Verify user owns this record
        cursor.execute('''
            SELECT cr.file_id FROM cdr_records cr
            JOIN uploaded_files uf ON cr.file_id = uf.file_id
            WHERE cr.record_id = %s AND uf.user_id = %s
        ''', (record_id, user_id))
        
        if not cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({'error': 'Record not found'}), 404
        
        # Update record
        cursor.execute('''
            UPDATE cdr_records
            SET phone_number = %s, duration = %s, cost = %s, call_date = %s
            WHERE record_id = %s
        ''', (data.get('phone_number'), data.get('duration'), 
              data.get('cost'), data.get('call_date'), record_id))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Record updated'})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cdr-records/<int:record_id>', methods=['DELETE'])
@login_required
def delete_cdr_record(record_id):
    """Delete CDR record"""
    user_id = session['user_id']
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Verify user owns this record
        cursor.execute('''
            SELECT cr.file_id FROM cdr_records cr
            JOIN uploaded_files uf ON cr.file_id = uf.file_id
            WHERE cr.record_id = %s AND uf.user_id = %s
        ''', (record_id, user_id))
        
        if not cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({'error': 'Record not found'}), 404
        
        # Delete record
        cursor.execute('DELETE FROM cdr_records WHERE record_id = %s', (record_id,))
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({'success': True, 'message': 'Record deleted'})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== Analysis Routes ====================

@app.route('/analysis')
@login_required
def analysis_page():
    """Analysis page"""
    return render_template('analysis.html')

@app.route('/api/files')
@login_required
def get_files():
    """Get user's uploaded files"""
    user_id = session['user_id']
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT uf.file_id, uf.file_name, n.network_name, uf.upload_date
            FROM uploaded_files uf
            JOIN networks n ON uf.network_id = n.network_id
            WHERE uf.user_id = %s
            ORDER BY uf.upload_date DESC
        ''', (user_id,))
        
        files = []
        for row in cursor.fetchall():
            files.append({
                'file_id': row[0],
                'file_name': row[1],
                'network_name': row[2],
                'upload_date': str(row[3])
            })
        
        cursor.close()
        conn.close()
        
        return jsonify(files)
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analyze/<int:file_id>', methods=['POST'])
@login_required
def analyze_file(file_id):
    """Perform regression analysis on file"""
    user_id = session['user_id']
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Verify user owns this file
        cursor.execute(
            'SELECT file_id FROM uploaded_files WHERE file_id = %s AND user_id = %s',
            (file_id, user_id)
        )
        
        if not cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({'error': 'File not found'}), 404
        
        # Get CDR records
        cursor.execute('''
            SELECT duration, cost FROM cdr_records WHERE file_id = %s
        ''', (file_id,))
        
        records = cursor.fetchall()
        
        if len(records) < 2:
            cursor.close()
            conn.close()
            return jsonify({'error': 'Insufficient data for analysis'}), 400
        
        # Prepare data for regression
        X = np.array([[r[0]] for r in records])  # duration
        y = np.array([r[1] for r in records])    # cost
        
        # Perform linear regression
        model = LinearRegression()
        model.fit(X, y)
        
        prediction = model.predict([[100]])[0]  # Predict cost for 100 minutes
        coefficient = model.coef_[0]
        intercept = model.intercept_
        r_squared = model.score(X, y)
        
        # Save analysis results
        cursor.execute('''
            INSERT INTO analysis_results (file_id, prediction, coefficient, intercept)
            VALUES (%s, %s, %s, %s)
        ''', (file_id, prediction, coefficient, intercept))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'prediction': round(prediction, 2),
            'coefficient': round(coefficient, 4),
            'intercept': round(intercept, 2),
            'r_squared': round(r_squared, 4),
            'equation': f'Cost = {coefficient:.4f} × Duration + {intercept:.2f}'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analysis-results/<int:file_id>')
@login_required
def get_analysis_results(file_id):
    """Get analysis results for a file"""
    user_id = session['user_id']
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Verify user owns this file
        cursor.execute(
            'SELECT file_id FROM uploaded_files WHERE file_id = %s AND user_id = %s',
            (file_id, user_id)
        )
        
        if not cursor.fetchone():
            cursor.close()
            conn.close()
            return jsonify({'error': 'File not found'}), 404
        
        # Get analysis results
        cursor.execute('''
            SELECT result_id, prediction, coefficient, intercept, created_at
            FROM analysis_results
            WHERE file_id = %s
            ORDER BY created_at DESC
            LIMIT 1
        ''', (file_id,))
        
        result = cursor.fetchone()
        cursor.close()
        conn.close()
        
        if result:
            return jsonify({
                'result_id': result[0],
                'prediction': round(result[1], 2),
                'coefficient': round(result[2], 4),
                'intercept': round(result[3], 2),
                'created_at': str(result[4]),
                'equation': f'Cost = {result[2]:.4f} × Duration + {result[3]:.2f}'
            })
        
        return jsonify({'error': 'No analysis results found'}), 404
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
