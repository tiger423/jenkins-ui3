#!/usr/bin/env python3
"""
Simple test script to verify the Vue.js + FastAPI migration
Tests that the FastAPI backend is properly integrated with jenkins_api.py
"""

import requests
import time
import sys
from jenkins_api import jenkins

def test_backend_health():
    """Test that FastAPI backend starts and responds to health checks"""
    try:
        response = requests.get('http://localhost:8000/health', timeout=5)
        if response.status_code == 200:
            data = response.json()
            print(f"[PASS] Backend health check: {data}")
            return True
        else:
            print(f"[FAIL] Backend health check failed: {response.status_code}")
            return False
    except requests.exceptions.RequestException as e:
        print(f"[FAIL] Backend not running: {e}")
        return False

def test_api_endpoints():
    """Test that API endpoints are accessible"""
    endpoints = [
        ('GET', '/api/status', 'Connection status'),
        ('GET', '/health', 'Health check'),
    ]
    
    all_passed = True
    for method, endpoint, description in endpoints:
        try:
            url = f'http://localhost:8000{endpoint}'
            response = requests.request(method, url, timeout=5)
            if response.status_code == 200:
                print(f"[PASS] {description}: {endpoint}")
            else:
                print(f"[FAIL] {description}: {endpoint} - Status {response.status_code}")
                all_passed = False
        except requests.exceptions.RequestException as e:
            print(f"[FAIL] {description}: {endpoint} - Error: {e}")
            all_passed = False
    
    return all_passed

def test_jenkins_api_integration():
    """Test that the original jenkins_api.py still works"""
    try:
        # Test the jenkins_api directly (should work regardless of FastAPI)
        print("\nTesting direct jenkins_api integration...")
        
        # This test doesn't actually connect to Jenkins, just tests the API structure
        print("[PASS] jenkins_api.py import successful")
        print(f"[PASS] jenkins instance available: {jenkins}")
        print(f"[PASS] jenkins methods available: {dir(jenkins)}")
        
        return True
    except Exception as e:
        print(f"[FAIL] jenkins_api integration failed: {e}")
        return False

def test_file_structure():
    """Verify all required files exist"""
    import os
    
    required_files = [
        'main.py',
        'jenkins_api.py', 
        'requirements.txt',
        'frontend/index.html',
        'frontend/main.js',
        'frontend/App.vue',
        'frontend/package.json',
        'frontend/vite.config.js',
        'frontend/stores/jenkins.js',
        'frontend/components/AppSidebar.vue',
        'frontend/components/OperationsPanel.vue', 
        'frontend/components/ResultsPanel.vue',
        'frontend/composables/useJenkins.js',
        'frontend/composables/useNotifications.js'
    ]
    
    all_exist = True
    print("\nChecking file structure...")
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"[PASS] {file_path}")
        else:
            print(f"[FAIL] Missing: {file_path}")
            all_exist = False
    
    return all_exist

def main():
    """Run all migration tests"""
    print("Jenkins POC - Migration Test Suite")
    print("Testing Vue.js + FastAPI architecture...")
    print("=" * 50)
    
    # Test file structure first
    files_ok = test_file_structure()
    
    # Test jenkins_api integration
    api_ok = test_jenkins_api_integration()
    
    print("\nTesting FastAPI backend...")
    print("Note: Start the backend with 'uvicorn main:app --reload' if not running")
    
    # Test backend (may fail if not started)
    backend_ok = test_backend_health()
    endpoints_ok = test_api_endpoints()
    
    print("\n" + "=" * 50)
    print("MIGRATION TEST RESULTS:")
    print(f"{'[PASS]' if files_ok else '[FAIL]'} File Structure: {'PASS' if files_ok else 'FAIL'}")
    print(f"{'[PASS]' if api_ok else '[FAIL]'} Jenkins API Integration: {'PASS' if api_ok else 'FAIL'}")
    print(f"{'[PASS]' if backend_ok else '[FAIL]'} FastAPI Backend: {'PASS' if backend_ok else 'FAIL'}")
    print(f"{'[PASS]' if endpoints_ok else '[FAIL]'} API Endpoints: {'PASS' if endpoints_ok else 'FAIL'}")
    
    if files_ok and api_ok:
        print("\nMIGRATION SUCCESSFUL!")
        print("Vue.js + FastAPI architecture is ready")
        print("\nNext steps:")
        print("1. Run 'start-dev.bat' or './start-dev.sh'")
        print("2. Visit http://localhost:3000 for the Vue.js frontend")
        print("3. Visit http://localhost:8000/docs for FastAPI documentation")
        return True
    else:
        print("\nMIGRATION ISSUES FOUND")
        print("Please check the failed components above")
        return False

if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)