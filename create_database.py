#!/usr/bin/env python3
"""
Database creation script for CDR Analysis System
Run this once to create the database and tables
"""

import mysql.connector
from mysql.connector import Error

def create_database():
    """Create database and tables"""
    
    # Connect to MySQL without database
    try:
        conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password=''  # Change if you have MySQL password
        )
        cursor = conn.cursor()
        print("✅ Connected to MySQL")
        
        # Read and execute SQL file
        with open('database.sql', 'r') as f:
            sql_script = f.read()
        
        # Split by semicolon and execute each statement
        statements = sql_script.split(';')
        
        for i, statement in enumerate(statements):
            statement = statement.strip()
            if statement:
                try:
                    cursor.execute(statement)
                    print(f"✅ Statement {i+1} executed")
                except Error as e:
                    # Ignore "database already exists" error
                    if 'already exists' not in str(e):
                        print(f"⚠️  Statement {i+1} error: {e}")
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print("\n✅ Database created successfully!")
        print("✅ All tables created!")
        
        # Test connection to new database
        test_conn = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='cdr_analysis_system'
        )
        test_cursor = test_conn.cursor()
        test_cursor.execute("SHOW TABLES;")
        tables = test_cursor.fetchall()
        print(f"\n📊 Tables created: {len(tables)}")
        for table in tables:
            print(f"   - {table[0]}")
        
        test_cursor.close()
        test_conn.close()
        
        print("\n🎉 Database setup complete!")
        
    except Error as e:
        print(f"❌ Error: {e}")
        print("\nMake sure:")
        print("1. MySQL is running")
        print("2. User 'root' exists")
        print("3. If you have a password, update it in this script")

if __name__ == '__main__':
    create_database()
