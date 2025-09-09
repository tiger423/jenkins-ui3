# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

This is a Jenkins Integration POC - a modern web-based GUI for managing SSD test jobs. **Version 2.0** has been completely rewritten with FastAPI backend + Vue.js frontend architecture, replacing the original Streamlit implementation while preserving all functionality.

**Key Design Decisions**: 
- Uses direct Jenkins REST API calls instead of the python-jenkins library to ensure Python 3.12 compatibility
- Modern component-based frontend with Vue.js 3 and Composition API
- RESTful FastAPI backend for better separation of concerns
- Reactive state management with Pinia

## Architecture (Version 2.0)

The new architecture uses modern web technologies with clean separation:

**Backend (FastAPI)**:
- **`main.py`** - FastAPI application with REST API endpoints
- **`jenkins_api.py`** - Pure Jenkins REST API client (unchanged, reusable)
- **`example_usage.py`** - API usage examples (legacy reference)

**Frontend (Vue.js)**:
- **`frontend/`** - Complete Vue.js 3 application
- **Component-based architecture** with reusable UI components
- **Pinia store** for reactive state management
- **Composables** for reusable business logic

### Backend Layer (`main.py`)
- FastAPI REST API server providing Jenkins operations
- CORS-enabled for frontend communication
- Pydantic models for request/response validation
- All endpoints return consistent `ApiResponse` format
- Serves frontend static files in production

### Frontend Layer (`frontend/`)
- **Components**: `AppSidebar.vue`, `OperationsPanel.vue`, `ResultsPanel.vue`
- **State Management**: Pinia store (`stores/jenkins.js`)
- **Composables**: `useJenkins.js`, `useNotifications.js`
- **Build System**: Vite for development and production builds

### API Layer (`jenkins_api.py`) - Unchanged
- `JenkinsAPI` class with session management
- Global `jenkins` instance for easy import: `from jenkins_api import jenkins`
- All methods return `Tuple[result, error]` for consistent error handling
- HTTP Basic Auth with comprehensive error mapping (401, 403, 404, timeouts)

## Common Commands

### Quick Start (Version 2.0)
```bash
# Automated setup and start (Windows)
start-dev.bat

# Automated setup and start (Unix/macOS)
chmod +x start-dev.sh
./start-dev.sh
```

### Manual Development Setup
```bash
# Install Python dependencies
pip install -r requirements.txt

# Install Node.js dependencies
cd frontend
npm install
cd ..

# Start FastAPI backend (Terminal 1)
uvicorn main:app --reload --port 8000

# Start Vue.js frontend (Terminal 2)
cd frontend
npm run dev
```

### Production Build
```bash
# Build frontend for production
cd frontend
npm run build
cd ..

# Start production server
uvicorn main:app --host 0.0.0.0 --port 8000
```

### Legacy Commands (Streamlit - v1.0)
```bash
# Run legacy Streamlit interface
streamlit run jenkins_ui.py

# Run API examples
python example_usage.py
```

### Development Workflow
```bash
# Test Jenkins API directly
python -c "from jenkins_api import jenkins; print(jenkins.connect('http://172.18.3.50:8080', 've', 've'))"

# Health check FastAPI backend
curl http://localhost:8000/health

# Test API endpoint
curl http://localhost:8000/api/status
```

## Key Implementation Details

### Connection Management
- Uses requests.Session() for connection pooling
- Base64 encoded Basic Auth headers
- SSL verification disabled for development (requests verify=False)
- 10-second timeout on all requests

### Jenkins API Endpoints Used
- `/api/json` - Server info and version detection
- `/me/api/json` - Current user information  
- `/job/{name}/api/json` - Job details and build history
- `/job/{name}/config.xml` - Job configuration and pipeline scripts

### Error Handling Pattern
```python
# Consistent throughout codebase
result, error = api_method()
if error:
    return None, f"Operation failed: {error}"
return result, None
```

### Version Detection
Jenkins version extracted from HTTP headers (X-Jenkins, X-Jenkins-Version) with JSON fallback for compatibility across Jenkins versions.

## Development Environment

### Target Configuration
- **Jenkins Server**: http://172.18.3.50:8080 (internal network)
- **Test Credentials**: username="ve", password="ve"
- **Python**: 3.12+ (native compatibility, no legacy dependencies)
- **Platform**: Ubuntu 24.04 target, Windows development

### Security Notes
- Development uses HTTP Basic Auth over internal network
- SSL warnings suppressed for demo environment
- Credentials stored in session state only (not persistent)
- Production requires HTTPS and token-based auth

## File Structure (Version 2.0)
```
jenkins-ui3/
├── main.py              # FastAPI backend application
├── jenkins_api.py       # Core API communication layer (unchanged)
├── jenkins_ui.py        # Legacy Streamlit interface (v1.0)
├── example_usage.py     # API usage examples
├── requirements.txt     # Python dependencies (FastAPI + legacy)
├── start-dev.bat        # Windows development startup script
├── start-dev.sh         # Unix/macOS development startup script
├── frontend/            # Vue.js frontend application
│   ├── index.html       # Main HTML file
│   ├── main.js          # Vue app initialization
│   ├── App.vue          # Root Vue component
│   ├── package.json     # Node.js dependencies
│   ├── vite.config.js   # Vite build configuration
│   ├── components/      # Vue components
│   │   ├── AppSidebar.vue       # Connection controls
│   │   ├── OperationsPanel.vue  # Operations buttons
│   │   └── ResultsPanel.vue     # Results display
│   ├── stores/          # Pinia state management
│   │   └── jenkins.js   # Jenkins data store
│   ├── composables/     # Reusable composition functions
│   │   ├── useJenkins.js        # Jenkins API integration
│   │   └── useNotifications.js  # Notification management
│   └── styles/          # CSS styles
│       └── main.css     # Global styles
└── CLAUDE.md           # This documentation file
```

### Key Files Explained

**Backend Files**:
- `main.py` - FastAPI server with REST API endpoints
- `jenkins_api.py` - Unchanged Jenkins API client (fully reusable)

**Frontend Files**:
- `App.vue` - Root component with layout and routing
- `components/*.vue` - UI components mapping to original Streamlit sections
- `stores/jenkins.js` - Reactive state management (replaces st.session_state)
- `composables/*.js` - Reusable business logic and API calls

## Testing and Debugging

### Manual Testing (Version 2.0)
- **Frontend**: http://localhost:3000 - Vue.js development server
- **Backend API**: http://localhost:8000 - FastAPI with interactive docs
- **Health Check**: http://localhost:8000/health - API status
- **API Documentation**: http://localhost:8000/docs - Swagger UI

### Legacy Testing (Version 1.0)
- Use "Debug Info" button in UI for HTTP header inspection
- `example_usage.py` provides comprehensive API testing
- Connection test shows user info and Jenkins version

### Common Issues
- **Connection refused**: Check Jenkins server is running on 172.18.3.50:8080
- **401 errors**: Verify credentials (default: ve/ve)
- **Port conflicts**: Ensure ports 3000 and 8000 are available
- **CORS errors**: Backend automatically handles CORS for frontend
- **Unknown version**: Use debug info to inspect headers
- **Build errors**: Run `npm install` in frontend directory

### Debugging
- **Backend logs**: Check uvicorn console output
- **Frontend logs**: Check browser developer console
- **API testing**: Use http://localhost:8000/docs for interactive API testing
- **State debugging**: Vue DevTools extension shows Pinia store state

## Extending the System

### Adding New API Methods (Version 2.0)
1. **Backend**: Add endpoint to `main.py` following FastAPI patterns
2. **Store**: Add action to `stores/jenkins.js` for state management
3. **Frontend**: Add UI components or buttons to relevant Vue components
4. **API Client**: Optionally add method to `composables/useJenkins.js`

Example:
```python
# main.py - Add new endpoint
@app.get("/api/new-operation", response_model=ApiResponse)
async def new_operation():
    # Implementation
    pass
```

```javascript
// stores/jenkins.js - Add store action
async newOperation() {
  const response = await fetch('/api/new-operation')
  // Handle response
}
```

### Adding New UI Components
1. Create new `.vue` file in `frontend/components/`
2. Import and use in `App.vue` or other components
3. Connect to Pinia store for reactive data
4. Use composables for reusable logic

### Legacy Extension (Version 1.0)
1. Add method to `JenkinsAPI` class in `jenkins_api.py`
2. Follow pattern: `def method_name(self) -> Tuple[result, error]:`
3. Use `self.make_request(endpoint)` for consistent error handling
4. Update UI in `jenkins_ui.py` if needed

### Integration with Other Programs
```python
# Direct API usage (works with both versions)
from jenkins_api import jenkins

# Connect and use API
success, msg = jenkins.connect("http://server:8080", "user", "pass") 
jobs, error = jenkins.get_jobs()
jenkins.disconnect()
```

```python
# FastAPI integration
import requests

# Use REST API endpoints
response = requests.post('http://localhost:8000/api/connect', 
                        json={'server_url': 'http://server:8080', 
                              'username': 'user', 'password': 'pass'})
```

The API layer is completely reusable and can be imported into any Python application for Jenkins automation.

## Migration Notes (v1.0 → v2.0)

### What Changed
- **UI Framework**: Streamlit → Vue.js 3
- **Backend**: Streamlit server → FastAPI
- **State Management**: `st.session_state` → Pinia store
- **Architecture**: Monolithic → Microservices (frontend/backend separation)

### What Stayed the Same
- **Jenkins API Layer**: `jenkins_api.py` unchanged
- **All functionality**: 100% feature parity with original
- **Default configuration**: Same Jenkins server and credentials
- **API patterns**: Same error handling and response formats

### Benefits of v2.0
- **Performance**: Faster loading and more responsive UI
- **Maintainability**: Component-based architecture
- **Extensibility**: Easy to add new features
- **Modern stack**: Industry-standard technologies
- **API-first**: Backend can be used independently
- **Responsive**: Mobile-friendly design

### Backward Compatibility
- Legacy Streamlit interface (`jenkins_ui.py`) still available
- Original `jenkins_api.py` unchanged and fully compatible
- All existing integrations continue to work