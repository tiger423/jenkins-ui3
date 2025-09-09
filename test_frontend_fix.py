#!/usr/bin/env python3
"""
Test script to verify the Vue.js frontend fix
Checks that all missing functionality has been implemented
"""

import os
import json

def test_frontend_structure():
    """Test that all required frontend files exist and have correct structure"""
    
    required_files = [
        # Core Vue.js files
        'frontend/index.html',
        'frontend/main.js', 
        'frontend/App.vue',
        'frontend/package.json',
        'frontend/vite.config.js',
        
        # Components with missing functionality
        'frontend/components/AppSidebar.vue',
        'frontend/components/OperationsPanel.vue',
        'frontend/components/ResultsPanel.vue',
        
        # State management
        'frontend/stores/jenkins.js',
        
        # Composables for functionality
        'frontend/composables/useJenkins.js',
        'frontend/composables/useNotifications.js',
        
        # Styles
        'frontend/styles/main.css'
    ]
    
    print("Testing Vue.js Frontend Structure...")
    print("=" * 50)
    
    missing_files = []
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"[PASS] {file_path}")
        else:
            print(f"[FAIL] Missing: {file_path}")
            missing_files.append(file_path)
    
    return len(missing_files) == 0

def test_package_json_dependencies():
    """Test that package.json has correct Vue.js dependencies"""
    
    print("\nTesting Package Dependencies...")
    
    try:
        with open('frontend/package.json', 'r') as f:
            package_data = json.load(f)
        
        required_deps = {
            'vue': '^3.3.8',
            'pinia': '^2.1.7'
        }
        
        required_dev_deps = {
            'vite': '^5.0.0', 
            '@vitejs/plugin-vue': '^4.5.0'
        }
        
        deps = package_data.get('dependencies', {})
        dev_deps = package_data.get('devDependencies', {})
        
        all_good = True
        
        for dep, version in required_deps.items():
            if dep in deps:
                print(f"[PASS] {dep}: {deps[dep]}")
            else:
                print(f"[FAIL] Missing dependency: {dep}")
                all_good = False
        
        for dep, version in required_dev_deps.items():
            if dep in dev_deps:
                print(f"[PASS] {dep}: {dev_deps[dep]} (dev)")
            else:
                print(f"[FAIL] Missing dev dependency: {dep}")
                all_good = False
        
        # Check scripts
        scripts = package_data.get('scripts', {})
        if 'dev' in scripts and 'vite' in scripts['dev']:
            print("[PASS] dev script: vite")
        else:
            print("[FAIL] Missing or incorrect dev script")
            all_good = False
            
        return all_good
        
    except Exception as e:
        print(f"[FAIL] Error reading package.json: {e}")
        return False

def test_missing_functionality():
    """Test that previously missing functionality is now implemented"""
    
    print("\nTesting Missing Functionality Implementation...")
    
    functionality_tests = []
    
    # Test OperationsPanel has job search and selection
    try:
        with open('frontend/components/OperationsPanel.vue', 'r') as f:
            operations_content = f.read()
        
        if 'job-search' in operations_content and 'Search Jobs' in operations_content:
            print("[PASS] Job search functionality implemented")
            functionality_tests.append(True)
        else:
            print("[FAIL] Job search functionality missing")
            functionality_tests.append(False)
        
        if 'job-list' in operations_content and 'selectJob' in operations_content:
            print("[PASS] Job selection functionality implemented")
            functionality_tests.append(True)
        else:
            print("[FAIL] Job selection functionality missing")
            functionality_tests.append(False)
        
        if 'Get Job Detail' in operations_content and 'handleJobDetail' in operations_content:
            print("[PASS] Job detail functionality implemented")
            functionality_tests.append(True)
        else:
            print("[FAIL] Job detail functionality missing")
            functionality_tests.append(False)
            
    except Exception as e:
        print(f"[FAIL] Error reading OperationsPanel.vue: {e}")
        functionality_tests.append(False)
    
    # Test Pinia store has job search state
    try:
        with open('frontend/stores/jenkins.js', 'r') as f:
            store_content = f.read()
        
        if 'jobSearchTerm' in store_content and 'getFilteredJobs' in store_content:
            print("[PASS] Job search state management implemented")
            functionality_tests.append(True)
        else:
            print("[FAIL] Job search state management missing")
            functionality_tests.append(False)
            
    except Exception as e:
        print(f"[FAIL] Error reading jenkins store: {e}")
        functionality_tests.append(False)
    
    return all(functionality_tests)

def test_api_integration():
    """Test that API integration matches FastAPI backend"""
    
    print("\nTesting API Integration...")
    
    try:
        with open('frontend/stores/jenkins.js', 'r') as f:
            store_content = f.read()
        
        # Check for correct API endpoints that match FastAPI backend
        correct_endpoints = [
            '/api/connect',
            '/api/disconnect', 
            '/api/status',
            '/api/test-connection',
            '/api/jobs',
            '/api/server-info',
            '/api/debug-info'
        ]
        
        all_correct = True
        for endpoint in correct_endpoints:
            if endpoint in store_content:
                print(f"[PASS] API endpoint: {endpoint}")
            else:
                print(f"[FAIL] Missing API endpoint: {endpoint}")
                all_correct = False
        
        # Check that wrong endpoints (from old Express frontend) are not present
        wrong_endpoints = ['/api/version', '/api/user']
        for endpoint in wrong_endpoints:
            if endpoint in store_content:
                print(f"[FAIL] Incorrect endpoint found: {endpoint}")
                all_correct = False
            else:
                print(f"[PASS] Incorrect endpoint removed: {endpoint}")
        
        return all_correct
        
    except Exception as e:
        print(f"[FAIL] Error testing API integration: {e}")
        return False

def main():
    """Run all frontend fix tests"""
    
    print("Jenkins POC - Frontend Fix Verification")
    print("Testing Vue.js implementation with missing functionality")
    print("=" * 60)
    
    # Run all tests
    structure_ok = test_frontend_structure()
    deps_ok = test_package_json_dependencies()
    functionality_ok = test_missing_functionality()
    api_ok = test_api_integration()
    
    print("\n" + "=" * 60)
    print("📋 FRONTEND FIX TEST RESULTS:")
    print(f"{'[PASS]' if structure_ok else '[FAIL]'} File Structure: {'PASS' if structure_ok else 'FAIL'}")
    print(f"{'[PASS]' if deps_ok else '[FAIL]'} Dependencies: {'PASS' if deps_ok else 'FAIL'}")
    print(f"{'[PASS]' if functionality_ok else '[FAIL]'} Missing Functionality: {'PASS' if functionality_ok else 'FAIL'}")
    print(f"{'[PASS]' if api_ok else '[FAIL]'} API Integration: {'PASS' if api_ok else 'FAIL'}")
    
    if all([structure_ok, deps_ok, functionality_ok, api_ok]):
        print("\nFRONTEND FIX SUCCESSFUL!")
        print("All missing functionality has been implemented:")
        print("  • Vue.js 3 + Pinia + Vite architecture")
        print("  • Job search and filtering")
        print("  • Job selection and details") 
        print("  • Proper API integration with FastAPI")
        print("  • Comprehensive UI with all operations")
        print("\nNext steps:")
        print("1. Install dependencies: cd frontend && npm install")
        print("2. Run development server: npm run dev (port 3000)")
        print("3. Start FastAPI backend: uvicorn main:app --reload (port 8000)")
        return True
    else:
        print("\nFRONTEND FIX ISSUES FOUND")
        print("Please check the failed components above")
        return False

if __name__ == '__main__':
    import sys
    success = main()
    sys.exit(0 if success else 1)