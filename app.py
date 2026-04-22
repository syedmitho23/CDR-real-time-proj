import sqlite3
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash
from sklearn.linear_model import LinearRegression
import numpy as np
import pandas as pd
import os
from datetime import datetime
from functools import wraps
import io

app = Flask(__name__)
app.secret_key = 'your_secret_key_here_change_in_production'

# Database file path
DB_FILE = 'cdr_analysis.db'

def init_database():
    """Initialize SQLite database with required tables"""
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        
        # Create users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Create uploaded_files table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS uploaded_files (
                file_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                filename TEXT NOT NULL,
                upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                record_count INTEGER DEFAULT 0,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        # Create CDR records table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS cdr_records (
                record_id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                phone_number TEXT,
                network_name TEXT,
                call_duration INTEGER,
                call_cost REAL,
                call_date TEXT,
                call_time TEXT,
                FOREIGN KEY (file_id) REFERENCES uploaded_files(file_id),
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        # Create analysis_results table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS analysis_results (
                analysis_id INTEGER PRIMARY KEY AUTOINCREMENT,
                file_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                equation TEXT,
                slope REAL,
                intercept REAL,
                r_squared REAL,
                analysis_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (file_id) REFERENCES uploaded_files(file_id),
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')
        
        conn.commit()
        conn.close()
        
        print("✅ SQLite Database initialized successfully")
        return True
    except Exception as e:
        print(f"⚠️  Database initialization error: {str(e)}")
        return False

# Initialize database on startup
init_database()

def get_db_connection():
    """Get SQLite database connection"""
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    return conn

def login_required(f):
    """Decorator to require login"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# ==================== AUTHENTICATION ROUTES ====================

@app.route('/register', methods=['GET', 'POST'])
def register_page():
    """Register page and registration handler"""
    if request.method == 'POST':
        try:
            data = request.get_json()
            name = data.get('name', '').strip()
            email = data.get('email', '').strip()
            password = data.get('password', '')
            
            if not all([name, email, password]):
                return jsonify({'success': False, 'message': 'All fields required'}), 400
            
            conn = get_db_connection()
            cursor = conn.cursor()
            
            # Check if email already exists
            cursor.execute('SELECT user_id FROM users WHERE email = ?', (email,))
            if cursor.fetchone():
                cursor.close()
                conn.close()
                return jsonify({'success': False, 'message': 'Email already exists'}), 400
            
            hashed_password = generate_password_hash(password)
            cursor.execute(
                'INSERT INTO users (name, email, password) VALUES (?, ?, ?)',
                (name, email, hashed_password)
            )
            conn.commit()
            cursor.close()
            conn.close()
            
            return jsonify({'success': True, 'message': 'Registration successful! Please login.'}), 201
        
        except Exception as err:
            print(f"Registration error: {err}")
            return jsonify({'success': False, 'message': f'Error: {str(err)}'}), 500
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    """Login page and login handler"""
    if request.method == 'POST':
        try:
            data = request.get_json()
            email = data.get('email', '').strip()
            password = data.get('password', '')
            
            if not all([email, password]):
                return jsonify({'success': False, 'message': 'Email and password required'}), 400
            
            conn = get_db_connection()
            cursor = conn.cursor()
            
            cursor.execute('SELECT user_id, password FROM users WHERE email = ?', (email,))
            result = cursor.fetchone()
            
            if result and check_password_hash(result['password'], password):
                session['user_id'] = result['user_id']
                cursor.close()
                conn.close()
                return jsonify({'success': True, 'message': 'Login successful'}), 200
            
            cursor.close()
            conn.close()
            return jsonify({'success': False, 'message': 'Invalid email or password'}), 401
        
        except Exception as err:
            print(f"Login error: {err}")
            return jsonify({'success': False, 'message': f'Error: {str(err)}'}), 500
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Logout user"""
    session.clear()
    return redirect(url_for('home'))

# ==================== DASHBOARD ROUTES ====================

@app.route('/')
def home():
    """Public home page"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('home.html')

@app.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard"""
    return render_template('dashboard.html')

@app.route('/api/stats')
@login_required
def get_stats():
    """Get user statistics"""
    user_id = session['user_id']
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get file count
        cursor.execute('SELECT COUNT(*) as count FROM uploaded_files WHERE user_id = ?', (user_id,))
        file_count = cursor.fetchone()['count']
        
        # Get record count
        cursor.execute('SELECT COUNT(*) as count FROM cdr_records WHERE user_id = ?', (user_id,))
        record_count = cursor.fetchone()['count']
        
        # Get total cost
        cursor.execute('SELECT SUM(call_cost) as total FROM cdr_records WHERE user_id = ?', (user_id,))
        result = cursor.fetchone()
        total_cost = result['total'] if result['total'] else 0
        
        # Get total duration
        cursor.execute('SELECT SUM(call_duration) as total FROM cdr_records WHERE user_id = ?', (user_id,))
        result = cursor.fetchone()
        total_duration = result['total'] if result['total'] else 0
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'files': file_count,
            'records': record_count,
            'cost': round(total_cost, 2),
            'duration': total_duration
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cdr-records')
@login_required
def get_cdr_records():
    """Get CDR records with pagination"""
    user_id = session['user_id']
    page = request.args.get('page', 1, type=int)
    per_page = 10
    offset = (page - 1) * per_page
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get records
        cursor.execute('''
            SELECT record_id, phone_number, network_name, call_duration, call_cost, call_date, call_time
            FROM cdr_records WHERE user_id = ? ORDER BY call_date DESC LIMIT ? OFFSET ?
        ''', (user_id, per_page, offset))
        
        records = []
        for row in cursor.fetchall():
            records.append({
                'record_id': row['record_id'],
                'phone_number': row['phone_number'],
                'network_name': row['network_name'],
                'call_duration': row['call_duration'],
                'call_cost': row['call_cost'],
                'call_date': row['call_date'],
                'call_time': row['call_time']
            })
        
        # Get total count
        cursor.execute('SELECT COUNT(*) as count FROM cdr_records WHERE user_id = ?', (user_id,))
        total = cursor.fetchone()['count']
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'records': records,
            'total': total,
            'pages': (total + per_page - 1) // per_page
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/cdr-records/<int:record_id>', methods=['PUT', 'DELETE'])
@login_required
def manage_record(record_id):
    """Update or delete a CDR record"""
    user_id = session['user_id']
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        if request.method == 'PUT':
            data = request.get_json()
            cursor.execute('''
                UPDATE cdr_records SET phone_number = ?, network_name = ?, 
                call_duration = ?, call_cost = ? WHERE record_id = ? AND user_id = ?
            ''', (
                data.get('phone_number'),
                data.get('network_name'),
                data.get('call_duration'),
                data.get('call_cost'),
                record_id,
                user_id
            ))
            conn.commit()
            
        elif request.method == 'DELETE':
            cursor.execute('DELETE FROM cdr_records WHERE record_id = ? AND user_id = ?', 
                         (record_id, user_id))
            conn.commit()
        
        cursor.close()
        conn.close()
        return jsonify({'success': True}), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== FILE UPLOAD ROUTES ====================

@app.route('/upload')
@login_required
def upload_page():
    """Upload page"""
    return render_template('upload.html')

@app.route('/api/networks', methods=['GET'])
@login_required
def get_networks():
    """Get available networks"""
    networks = [
        {'id': 'Mobilink', 'name': 'Mobilink'},
        {'id': 'Zong', 'name': 'Zong'},
        {'id': 'Telenor', 'name': 'Telenor'},
        {'id': 'Ufone', 'name': 'Ufone'}
    ]
    return jsonify(networks), 200

@app.route('/api/upload', methods=['POST'])
@login_required
def upload_file():
    """Handle file upload"""
    user_id = session['user_id']
    
    try:
        if 'file' not in request.files:
            return jsonify({'success': False, 'message': 'No file provided'}), 400
        
        file = request.files['file']
        if file.filename == '':
            return jsonify({'success': False, 'message': 'No file selected'}), 400
        
        if not file.filename.endswith('.csv'):
            return jsonify({'success': False, 'message': 'Only CSV files allowed'}), 400
        
        network = request.form.get('network_id', 'Unknown')
        
        # Read CSV file
        stream = io.StringIO(file.stream.read().decode('utf8'))
        df = pd.read_csv(stream)
        
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Insert file record
        cursor.execute(
            'INSERT INTO uploaded_files (user_id, filename, record_count) VALUES (?, ?, ?)',
            (user_id, file.filename, len(df))
        )
        conn.commit()
        
        file_id = cursor.lastrowid
        
        # Calculate statistics
        total_duration = 0
        total_cost = 0.0
        
        # Insert CDR records
        for _, row in df.iterrows():
            duration = int(row.get('Duration', 0))
            cost = float(row.get('Cost', 0))
            total_duration += duration
            total_cost += cost
            
            cursor.execute('''
                INSERT INTO cdr_records (file_id, user_id, phone_number, network_name, 
                call_duration, call_cost, call_date, call_time)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                file_id, user_id,
                str(row.get('Phone Number', '')),
                network,
                duration,
                cost,
                str(row.get('Date', '')),
                str(row.get('Time', ''))
            ))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': f'File uploaded successfully',
            'file_id': file_id,
            'total_calls': len(df),
            'total_duration': total_duration,
            'total_cost': round(total_cost, 2)
        }), 201
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'}), 500

@app.route('/api/files')
@app.route('/api/uploaded-files')
@login_required
def get_uploaded_files():
    """Get list of uploaded files with details"""
    user_id = session['user_id']
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT file_id, filename, upload_date, record_count 
            FROM uploaded_files WHERE user_id = ? ORDER BY upload_date DESC
        ''', (user_id,))
        
        files = []
        for row in cursor.fetchall():
            file_id = row['file_id']
            
            # Get network name for this file
            cursor.execute('''
                SELECT DISTINCT network_name FROM cdr_records WHERE file_id = ? LIMIT 1
            ''', (file_id,))
            network_result = cursor.fetchone()
            network_name = network_result['network_name'] if network_result else 'Unknown'
            
            # Get statistics for this file
            cursor.execute('''
                SELECT COUNT(*) as total_calls, SUM(call_duration) as total_duration, SUM(call_cost) as total_cost
                FROM cdr_records WHERE file_id = ?
            ''', (file_id,))
            stats = cursor.fetchone()
            
            files.append({
                'file_id': file_id,
                'file_name': row['filename'],
                'filename': row['filename'],
                'network_name': network_name,
                'upload_date': row['upload_date'],
                'record_count': row['record_count'],
                'total_calls': stats['total_calls'] if stats['total_calls'] else 0,
                'total_duration': stats['total_duration'] if stats['total_duration'] else 0,
                'total_cost': round(stats['total_cost'], 2) if stats['total_cost'] else 0.0
            })
        
        cursor.close()
        conn.close()
        return jsonify(files), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/file/<int:file_id>/records')
@login_required
def get_file_records(file_id):
    """Get all records from a file grouped by network"""
    user_id = session['user_id']
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Verify file belongs to user
        cursor.execute('SELECT filename FROM uploaded_files WHERE file_id = ? AND user_id = ?', 
                      (file_id, user_id))
        file_info = cursor.fetchone()
        if not file_info:
            return jsonify({'error': 'File not found'}), 404
        
        # Get all records grouped by network
        cursor.execute('''
            SELECT network_name, COUNT(*) as count, 
                   SUM(call_duration) as total_duration,
                   SUM(call_cost) as total_cost,
                   AVG(call_duration) as avg_duration,
                   AVG(call_cost) as avg_cost
            FROM cdr_records
            WHERE file_id = ? AND user_id = ?
            GROUP BY network_name
            ORDER BY network_name
        ''', (file_id, user_id))
        
        networks = []
        for row in cursor.fetchall():
            networks.append({
                'network': row['network_name'],
                'total_calls': row['count'],
                'total_duration': row['total_duration'] if row['total_duration'] else 0,
                'total_cost': round(row['total_cost'], 2) if row['total_cost'] else 0.0,
                'avg_duration': round(row['avg_duration'], 2) if row['avg_duration'] else 0,
                'avg_cost': round(row['avg_cost'], 2) if row['avg_cost'] else 0.0
            })
        
        # Get all detailed records for the file
        cursor.execute('''
            SELECT record_id, phone_number, network_name, call_duration, call_cost, call_date, call_time
            FROM cdr_records
            WHERE file_id = ? AND user_id = ?
            ORDER BY network_name, call_date DESC
        ''', (file_id, user_id))
        
        records = []
        for row in cursor.fetchall():
            records.append({
                'record_id': row['record_id'],
                'phone_number': row['phone_number'],
                'network': row['network_name'],
                'duration': row['call_duration'],
                'cost': row['call_cost'],
                'date': row['call_date'],
                'time': row['call_time']
            })
        
        cursor.close()
        conn.close()
        
        return jsonify({
            'filename': file_info['filename'],
            'networks': networks,
            'records': records,
            'total_records': len(records)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ==================== ANALYSIS ROUTES ====================

@app.route('/analysis')
@login_required
def analysis_page():
    """Analysis page"""
    return render_template('analysis.html')

@app.route('/api/files')
@login_required
def get_files_list():
    """Get list of files for analysis"""
    user_id = session['user_id']
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT file_id, filename FROM uploaded_files WHERE user_id = ?
            ORDER BY upload_date DESC
        ''', (user_id,))
        
        files = [dict(row) for row in cursor.fetchall()]
        cursor.close()
        conn.close()
        return jsonify(files), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analyze/<int:file_id>', methods=['POST'])
@login_required
def analyze_file(file_id):
    """Perform linear regression analysis"""
    user_id = session['user_id']
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get CDR records for the file
        cursor.execute('''
            SELECT call_duration, call_cost FROM cdr_records 
            WHERE file_id = ? AND user_id = ?
        ''', (file_id, user_id))
        
        rows = cursor.fetchall()
        if not rows:
            return jsonify({'error': 'No data found'}), 404
        
        durations = np.array([float(row['call_duration']) for row in rows])
        costs = np.array([float(row['call_cost']) for row in rows])
        
        # Perform linear regression
        X = durations.reshape(-1, 1)
        model = LinearRegression()
        model.fit(X, costs)
        
        slope = float(model.coef_[0])
        intercept = float(model.intercept_)
        r_squared = float(model.score(X, costs))
        
        equation = f"Cost = {slope:.4f} × Duration + {intercept:.4f}"
        
        # Save analysis result
        cursor.execute('''
            INSERT INTO analysis_results (file_id, user_id, equation, slope, intercept, r_squared)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (file_id, user_id, equation, slope, intercept, r_squared))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'equation': equation,
            'slope': slope,
            'intercept': intercept,
            'r_squared': r_squared,
            'samples': len(rows)
        }), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analysis-results')
@login_required
def get_analysis_results():
    """Get all analysis results for user"""
    user_id = session['user_id']
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get all analysis results with file info
        cursor.execute('''
            SELECT ar.analysis_id, ar.file_id, ar.equation, ar.slope, ar.intercept, 
                   ar.r_squared, ar.analysis_date, uf.filename,
                   (SELECT COUNT(*) FROM cdr_records WHERE file_id = ar.file_id) as record_count,
                   (SELECT DISTINCT network_name FROM cdr_records WHERE file_id = ar.file_id LIMIT 1) as network
            FROM analysis_results ar
            JOIN uploaded_files uf ON ar.file_id = uf.file_id
            WHERE ar.user_id = ?
            ORDER BY ar.analysis_date DESC
        ''', (user_id,))
        
        results = []
        for row in cursor.fetchall():
            results.append({
                'analysis_id': row['analysis_id'],
                'file_id': row['file_id'],
                'filename': row['filename'],
                'network': row['network'],
                'equation': row['equation'],
                'slope': round(row['slope'], 4),
                'intercept': round(row['intercept'], 2),
                'r_squared': round(row['r_squared'] * 100, 2),
                'record_count': row['record_count'],
                'analysis_date': row['analysis_date']
            })
        
        cursor.close()
        conn.close()
        return jsonify(results), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/clear-data', methods=['POST'])
@login_required
def clear_user_data():
    """Clear all user's uploaded files and data"""
    user_id = session['user_id']
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get all file IDs for this user
        cursor.execute('SELECT file_id FROM uploaded_files WHERE user_id = ?', (user_id,))
        files = cursor.fetchall()
        file_ids = [row['file_id'] for row in files]
        
        # Delete analysis results
        cursor.execute('DELETE FROM analysis_results WHERE user_id = ?', (user_id,))
        
        # Delete CDR records
        cursor.execute('DELETE FROM cdr_records WHERE user_id = ?', (user_id,))
        
        # Delete uploaded files
        cursor.execute('DELETE FROM uploaded_files WHERE user_id = ?', (user_id,))
        
        conn.commit()
        cursor.close()
        conn.close()
        
        return jsonify({
            'success': True,
            'message': f'Cleared {len(file_ids)} file(s) and all associated data',
            'files_deleted': len(file_ids)
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/uploaded-files-summary')
@login_required
def get_uploaded_files_summary():
    """Get summary of all uploaded files"""
    user_id = session['user_id']
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Get all uploaded files with statistics grouped by network
        cursor.execute('''
            SELECT uf.file_id, uf.filename, uf.upload_date,
                   COUNT(DISTINCT cr.network_name) as networks_count,
                   SUM(CASE WHEN cr.network_name IS NOT NULL THEN 1 ELSE 0 END) as total_records,
                   ROUND(SUM(cr.call_duration), 0) as total_duration,
                   ROUND(SUM(cr.call_cost), 2) as total_cost,
                   MAX(CASE WHEN ar.analysis_id IS NOT NULL THEN 1 ELSE 0 END) as has_analysis,
                   ar.equation, ar.slope, ar.intercept, ar.r_squared
            FROM uploaded_files uf
            LEFT JOIN cdr_records cr ON uf.file_id = cr.file_id
            LEFT JOIN analysis_results ar ON uf.file_id = ar.file_id AND ar.user_id = ?
            WHERE uf.user_id = ?
            GROUP BY uf.file_id, uf.filename, uf.upload_date
            ORDER BY uf.upload_date DESC
        ''', (user_id, user_id))
        
        files = []
        for row in cursor.fetchall():
            analysis = None
            if row['has_analysis']:
                analysis = {
                    'equation': row['equation'],
                    'slope': round(row['slope'], 4) if row['slope'] else 0,
                    'intercept': round(row['intercept'], 2) if row['intercept'] else 0,
                    'r_squared': round(row['r_squared'] * 100, 2) if row['r_squared'] else 0
                }
            
            files.append({
                'file_id': row['file_id'],
                'filename': row['filename'],
                'upload_date': row['upload_date'],
                'networks_count': row['networks_count'] if row['networks_count'] else 0,
                'total_records': row['total_records'] if row['total_records'] else 0,
                'total_duration': row['total_duration'] if row['total_duration'] else 0,
                'total_cost': row['total_cost'] if row['total_cost'] else 0.0,
                'has_analysis': bool(row['has_analysis']),
                'analysis': analysis
            })
        
        cursor.close()
        conn.close()
        return jsonify(files), 200
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
