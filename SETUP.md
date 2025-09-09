# Jenkins POC Setup Guide - Vue.js + FastAPI

Complete guide to run the Jenkins POC with Vue.js frontend and FastAPI backend.

## 🔍 Prerequisites Check

### Required Software

**Python 3.12+ Installation**
```bash
# Check Python version
python --version
# Should show: Python 3.12.x or higher

# Alternative check
python -c "import sys; print(f'Python {sys.version}')"
```

**Node.js and npm Installation**
```bash
# Check Node.js version
node --version
# Should show: v18.x.x or higher

# Check npm version
npm --version
# Should show: 8.x.x or higher
```

**If missing:**
- **Python**: Download from https://python.org
- **Node.js**: Download from https://nodejs.org

## 📦 Installation Steps

### Step 1: Install Python Dependencies

```bash
# Navigate to project directory
cd jenkins-ui3

# Install Python packages
pip install -r requirements.txt

# Verify key packages installed
pip list | grep fastapi
pip list | grep uvicorn
pip list | grep requests
```

**Expected output:**
```
fastapi                   0.104.1
uvicorn                   0.24.0
requests                  2.31.0
```

### Step 2: Install Node.js Dependencies

```bash
# Navigate to frontend directory
cd frontend

# Install Node.js packages
npm install

# Verify installation
npm list --depth=0

# Go back to main directory
cd ..
```

**Expected output:**
```
jenkins-ui-vue@2.0.0
├── vue@3.3.8
├── pinia@2.1.7
└── vite@5.0.0
```

## 🚀 Running the Application

### Method A: Automated Scripts (Recommended)

**Windows:**
```bash
# Double-click or run in Command Prompt
start-dev.bat
```

**Unix/macOS:**
```bash
# Make executable and run
chmod +x start-dev.sh
./start-dev.sh
```

**What the scripts do:**
1. Install Python dependencies (if needed)
2. Install Node.js dependencies (if needed)  
3. Start FastAPI backend on port 8000
4. Start Vue.js frontend on port 3000
5. Open both in separate terminal windows

### Method B: Manual Start (Two Terminals)

**Terminal 1 - Start Backend:**
```bash
# In main directory (jenkins-ui3/)
uvicorn main:app --reload --port 8000
```

**Expected output:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process [12345] using StatReload
INFO:     Started server process [12346]
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

**Terminal 2 - Start Frontend:**
```bash
# In frontend directory
cd frontend
npm run dev
```

**Expected output:**
```
VITE v5.0.0  ready in 500ms

➜  Local:   http://localhost:3000/
➜  Network: use --host to expose
➜  press h to show help
```

### Method C: Production Build

```bash
# Build frontend for production
cd frontend
npm run build
cd ..

# Start production server (serves both API and built frontend)
uvicorn main:app --host 0.0.0.0 --port 8000
```

## ✅ Verification Steps

### 1. Backend Verification

**Check FastAPI is running:**
```bash
# Test health endpoint
curl http://localhost:8000/health

# Expected response:
{"status":"healthy","version":"2.0.0"}
```

**Access API documentation:**
- Open browser: http://localhost:8000/docs
- Should see FastAPI Swagger UI with all API endpoints

### 2. Frontend Verification

**Check Vue.js is running:**
- Open browser: http://localhost:3000
- Should see: "Jenkins POC - Vue Edition" with sidebar and panels

**Check browser console:**
- Press F12 → Console tab
- Should see no errors
- May see Vue.js DevTools detection message

### 3. Integration Test

**Run automated test:**
```bash
# Run migration test
python test_migration.py
```

**Expected output:**
```
Jenkins POC - Migration Test Suite
==================================================
[PASS] File Structure: PASS
[PASS] Jenkins API Integration: PASS  
[PASS] FastAPI Backend: PASS
[PASS] API Endpoints: PASS

MIGRATION SUCCESSFUL!
```

## 📱 Using the Application

### Access Points

| Service | URL | Description |
|---------|-----|-------------|
| **Vue.js UI** | http://localhost:3000 | Main user interface |
| **FastAPI API** | http://localhost:8000 | REST API endpoints |
| **API Docs** | http://localhost:8000/docs | Interactive API documentation |
| **Health Check** | http://localhost:8000/health | Backend status |

### Vue.js Interface Features

**Left Sidebar - Connection Panel:**
- Server URL input (default: http://172.18.3.50:8080)
- Username/Password fields (default: ve/ve)
- Connect/Disconnect buttons
- Connection status indicator

**Middle Panel - Operations:**
- 🔍 Test Connection
- 📋 List All Jobs  
- ℹ️ Server Info
- 🐛 Debug Info
- Job selection dropdown
- Display Job Detail button

**Right Panel - Results:**
- Operation results display
- Job details view
- Raw data expandable sections
- Clear buttons for cleanup

### Testing with Jenkins Server

**Default Test Configuration:**
```
Server URL: http://172.18.3.50:8080
Username: ve
Password: ve
```

**Connection Flow:**
1. Enter Jenkins server details in sidebar
2. Click "Connect" button
3. Wait for success notification
4. Jobs list automatically refreshes
5. Use operation buttons to test functionality

## 🔧 Troubleshooting

### Common Issues

**Port Already in Use:**
```bash
# Error: Port 8000 is already in use
Error: [Errno 98] Address already in use

# Solutions:
# 1. Find and kill process using port
netstat -tulpn | grep :8000
kill -9 <PID>

# 2. Use different port
uvicorn main:app --reload --port 8001

# 3. For frontend port conflict
cd frontend
npm run dev -- --port 3001
```

**Python Dependencies Issues:**
```bash
# Module not found errors
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall

# Permission errors (Windows)
pip install -r requirements.txt --user

# Virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Unix/macOS
venv\Scripts\activate     # Windows
pip install -r requirements.txt
```

**Node.js Dependencies Issues:**
```bash
# npm install fails
cd frontend
rm -rf node_modules package-lock.json
npm cache clean --force
npm install

# Permission errors (Unix/macOS)
sudo chown -R $(whoami) ~/.npm
npm install
```

**CORS Errors:**
```bash
# Browser console shows CORS errors
# Solution: Ensure both servers are running
# Backend: http://localhost:8000 (FastAPI handles CORS)
# Frontend: http://localhost:3000 (Vite dev server)
```

**Jenkins Connection Issues:**
```bash
# Connection refused to Jenkins server
# 1. Verify Jenkins server is accessible
curl http://172.18.3.50:8080/api/json

# 2. Check network connectivity
ping 172.18.3.50

# 3. Try different Jenkins server/credentials
# 4. Check Jenkins server logs for authentication issues
```

### Debug Information

**Backend Logs:**
- Check terminal running `uvicorn main:app --reload`
- Look for HTTP request logs and error messages

**Frontend Logs:**
- Open browser DevTools (F12)
- Check Console tab for JavaScript errors
- Check Network tab for API call failures

**API Testing:**
- Use http://localhost:8000/docs for direct API testing
- Test individual endpoints with curl or Postman

### Performance Tips

**Development:**
- Use `uvicorn main:app --reload` for auto-restart on changes
- Use `npm run dev` for hot-reload frontend development
- Keep DevTools open to monitor performance

**Production:**
- Use `npm run build` to create optimized frontend bundle
- Use `uvicorn main:app --workers 4` for multiple worker processes
- Consider using nginx as reverse proxy

## 🔄 Comparing with Original Streamlit

### Feature Parity Check

| Feature | Streamlit (v1.0) | Vue.js (v2.0) | Status |
|---------|------------------|---------------|---------|
| Connection Management | ✅ | ✅ | ✅ Complete |
| Test Connection | ✅ | ✅ | ✅ Complete |
| List Jobs | ✅ | ✅ | ✅ Complete |
| Server Info | ✅ | ✅ | ✅ Complete |
| Debug Info | ✅ | ✅ | ✅ Complete |
| Job Details | ✅ | ✅ | ✅ Complete |
| Session State | ✅ | ✅ | ✅ Complete |
| Real-time Updates | ✅ | ✅ | ✅ Enhanced |
| Mobile Responsive | ❌ | ✅ | ✅ New Feature |

### Running Original Streamlit (for comparison)

```bash
# Run legacy version alongside new version
streamlit run jenkins_ui.py --server.port 8501

# Access at: http://localhost:8501
# Compare with Vue.js version at: http://localhost:3000
```

## 🎯 Next Steps

1. **Start the Application**: Use `start-dev.bat` or manual method
2. **Test Basic Functionality**: Connect to Jenkins and run operations
3. **Explore API Documentation**: Visit http://localhost:8000/docs
4. **Development**: Modify Vue.js components or FastAPI endpoints
5. **Production Deployment**: Build and deploy to production server

## 📚 Additional Resources

- **FastAPI Documentation**: https://fastapi.tiangolo.com
- **Vue.js 3 Guide**: https://vuejs.org/guide/
- **Pinia Store**: https://pinia.vuejs.org
- **Vite Build Tool**: https://vitejs.dev

For issues or questions, check the troubleshooting section or refer to the original `CLAUDE.md` documentation.