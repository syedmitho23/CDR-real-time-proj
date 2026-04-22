#!/usr/bin/env python3
"""
API Testing Script for CDR Analysis System
Run this after starting the Flask app to test API endpoints
"""

import requests
import json
from datetime import datetime

BASE_URL = 'http://localhost:5000'

# Test credentials
TEST_EMAIL = 'testuser@example.com'
TEST_PASSWORD = 'test123'

def test_registration():
    """Test user registration"""
    print("\n🔐 Testing Registration...")
    
    data = {
        'name': 'Test User',
        'email': TEST_EMAIL,
        'password': TEST_PASSWORD
    }
    
    response = requests.post(f'{BASE_URL}/api/register', json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    return response.status_code in [201, 200]

def test_login(session):
    """Test user login"""
    print("\n🔓 Testing Login...")
    
    data = {
        'email': TEST_EMAIL,
        'password': TEST_PASSWORD
    }
    
    response = session.post(f'{BASE_URL}/api/login', json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    return response.status_code == 200

def test_get_networks(session):
    """Test getting networks"""
    print("\n🌐 Testing Get Networks...")
    
    response = session.get(f'{BASE_URL}/api/networks')
    print(f"Status: {response.status_code}")
    networks = response.json()
    print(f"Networks: {networks}")
    
    return len(networks) > 0

def test_dashboard_stats(session):
    """Test getting dashboard statistics"""
    print("\n📊 Testing Dashboard Stats...")
    
    response = session.get(f'{BASE_URL}/api/dashboard-stats')
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    return response.status_code == 200

def test_upload_file(session):
    """Test file upload"""
    print("\n📁 Testing File Upload...")
    
    # Read sample CSV
    try:
        with open('sample_cdr.csv', 'rb') as f:
            files = {'file': f}
            data = {'network_id': '1'}  # Mobilink
            
            response = session.post(f'{BASE_URL}/api/upload', files=files, data=data)
            print(f"Status: {response.status_code}")
            result = response.json()
            print(f"Response: {result}")
            
            return response.status_code == 201
    except FileNotFoundError:
        print("❌ sample_cdr.csv not found")
        return False

def test_get_cdr_records(session):
    """Test getting CDR records"""
    print("\n📋 Testing Get CDR Records...")
    
    response = session.get(f'{BASE_URL}/api/cdr-records?page=1')
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
    
    return response.status_code == 200

def test_get_files(session):
    """Test getting uploaded files"""
    print("\n📂 Testing Get Files...")
    
    response = session.get(f'{BASE_URL}/api/files')
    print(f"Status: {response.status_code}")
    files = response.json()
    print(f"Files: {files}")
    
    return isinstance(files, list)

def main():
    """Run all tests"""
    print("=" * 50)
    print("CDR Analysis System - API Test Suite")
    print("=" * 50)
    
    # Create session to maintain cookies
    session = requests.Session()
    
    try:
        # Test registration
        if not test_registration():
            print("⚠️  Registration may have failed (user might already exist)")
        
        # Test login
        if not test_login(session):
            print("❌ Login failed")
            return False
        
        print("\n✅ Login successful!")
        
        # Test authenticated endpoints
        test_get_networks(session)
        test_dashboard_stats(session)
        test_get_files(session)
        test_get_cdr_records(session)
        test_upload_file(session)
        
        print("\n" + "=" * 50)
        print("✅ All tests completed!")
        print("=" * 50)
        
    except requests.exceptions.ConnectionError:
        print("\n❌ Error: Cannot connect to server")
        print("Make sure Flask app is running on http://localhost:5000")
        return False
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        return False

if __name__ == '__main__':
    main()
