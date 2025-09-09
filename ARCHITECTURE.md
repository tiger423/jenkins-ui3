# Jenkins POC - Complete Architecture Documentation

## Table of Contents
1. [System Overview & Connection Architecture](#system-overview--connection-architecture)
2. [Technology Stack & Ports](#technology-stack--ports)
3. [File Structure & Responsibilities](#file-structure--responsibilities)
4. [Complete Function Flow Reference](#complete-function-flow-reference)
5. [Real-World Examples & Testing](#real-world-examples--testing)
6. [Troubleshooting & Development](#troubleshooting--development)
7. [API Reference Quick Guide](#api-reference-quick-guide)

---

## System Overview & Connection Architecture

### High-Level Architecture
```
Browser (localhost:3000) ←→ Vue.js Frontend ←→ Vite Proxy ←→ FastAPI Backend (localhost:8000) ←→ Jenkins Server (172.18.3.50:8080)
```

### Connection Flow Layers

#### Layer 1: Frontend-Backend Connection
- **Development**: Vue.js (port 3000) → Vite Proxy → FastAPI (port 8000)
- **Production**: FastAPI serves Vue.js build + API on same port (8000)
- **Protocol**: HTTP with JSON payloads
- **Authentication**: No auth between frontend/backend (same origin)

#### Layer 2: Backend-Jenkins Connection  
- **Client**: Python requests library with session management
- **Protocol**: HTTP with Basic Authentication
- **Format**: REST API calls to Jenkins JSON endpoints
- **Auth**: Base64 encoded `username:password` in Authorization header

---

## Technology Stack & Ports

### Frontend Stack
- **Framework**: Vue.js 3 with Composition API
- **State Management**: Pinia store
- **Build Tool**: Vite
- **Development Port**: 3000
- **Production**: Served by FastAPI

### Backend Stack
- **Framework**: FastAPI with Pydantic models
- **HTTP Client**: Python requests with session pooling
- **Port**: 8000
- **Documentation**: Auto-generated Swagger UI at `/docs`

### Jenkins Integration
- **Server**: http://172.18.3.50:8080
- **Authentication**: HTTP Basic Auth (ve:ve)
- **API**: Jenkins REST API endpoints
- **Format**: JSON responses

---

## File Structure & Responsibilities

### Frontend Files
```
frontend/
├── index.html                 # Main HTML entry point
├── main.js                    # Vue app initialization + Pinia
├── App.vue                    # Root component with 3-panel layout
├── vite.config.js             # Vite config with proxy to :8000
├── components/
│   ├── AppSidebar.vue         # Connection form + status display
│   ├── OperationsPanel.vue    # All operation buttons + job search
│   └── ResultsPanel.vue       # Results display + job details
├── stores/
│   └── jenkins.js             # Pinia store: all state + API calls
├── composables/
│   ├── useJenkins.js          # Jenkins API interaction logic
│   └── useNotifications.js    # Notification management
└── styles/
    └── main.css               # Global styles + responsive design
```

### Backend Files
```
├── main.py                    # FastAPI app + all API endpoints
├── jenkins_api.py             # Jenkins HTTP client (unchanged)
└── requirements.txt           # Python dependencies
```

### File Responsibilities

**Frontend Components**:
- `AppSidebar.vue`: Connection UI only
- `OperationsPanel.vue`: All buttons + job search/selection logic
- `ResultsPanel.vue`: Display results + job details + raw data

**State Management**:
- `stores/jenkins.js`: All API calls, state management, reactive data
- `composables/useJenkins.js`: Reusable API logic, utility functions

**Backend**:
- `main.py`: All REST endpoints, CORS, Pydantic models
- `jenkins_api.py`: Pure Jenkins HTTP client, no UI dependencies

---

## Complete Function Flow Reference

### Connection Functions

#### 1. Connect to Jenkins

**Frontend Trigger**:
```javascript
// File: frontend/components/AppSidebar.vue
// Method: handleConnect()
// Trigger: Click "Connect" button
await jenkinsStore.connect(serverUrl, username, password)
```

**Frontend-Backend Connection**:
```javascript
// File: frontend/stores/jenkins.js:connect()
const response = await fetch('/api/connect', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    server_url: 'http://172.18.3.50:8080',
    username: 've',
    password: 've'
  })
})
```

**Vite Proxy Routing**:
```
Browser Request: http://localhost:3000/api/connect
Vite Proxy →: http://localhost:8000/api/connect
```

**Backend Processing**:
```python
# File: main.py
@app.post("/api/connect", response_model=ApiResponse)
async def connect_jenkins(request: ConnectRequest):
    success, message = jenkins.connect(
        request.server_url,  # 'http://172.18.3.50:8080'
        request.username,    # 've'
        request.password     # 've'
    )
```

**Jenkins API Call**:
```python
# File: jenkins_api.py:connect()
# Creates Basic Auth header: Authorization: Basic dmU6dmU=
response = self.session.get(
    'http://172.18.3.50:8080/api/json',
    headers={'Authorization': 'Basic dmU6dmU='},
    verify=False,
    timeout=10
)
```

**Real Jenkins HTTP Request**:
```bash
curl -u "ve:ve" \
  -H "Accept: application/json" \
  "http://172.18.3.50:8080/api/json"
```

**Jenkins Response Example**:
```json
{
  "assignedLabels": [{}],
  "mode": "NORMAL", 
  "nodeDescription": "the master Jenkins node",
  "numExecutors": 2,
  "jobs": [...]
}
```

**Response Flow Back**:
```
Jenkins JSON → jenkins_api.py (success, message)
→ main.py ApiResponse{success: true, message: "Connected"}
→ frontend/stores/jenkins.js (updates state)
→ UI automatically updates (Vue reactivity)
```

#### 2. Disconnect from Jenkins

**Flow**: Button → `jenkinsStore.disconnect()` → `DELETE /api/disconnect` → `jenkins.disconnect()` → Clear session

**curl Test**:
```bash
curl -X DELETE http://localhost:8000/api/disconnect
```

#### 3. Connection Status Check

**Auto-triggered**: On app load and periodically
**Flow**: `jenkinsStore.checkConnectionStatus()` → `GET /api/status` → Check `jenkins.is_connected()`

---

### Operation Functions

#### 4. Test Connection

**Frontend Trigger**:
```javascript
// File: frontend/components/OperationsPanel.vue
// Method: handleTestConnection()
// Button: "🔍 Test Connection"
await jenkinsStore.testConnection()
```

**API Flow**:
```javascript
// Store call
fetch('/api/test-connection') // GET request
```

**Backend**:
```python
# main.py
@app.get("/api/test-connection")
async def test_connection():
    success, result = jenkins.test_connection()
```

**Jenkins Call**:
```python
# jenkins_api.py:test_connection()
response = self.session.get(
    'http://172.18.3.50:8080/me/api/json',  # Current user endpoint
    headers=self.auth_header
)
```

**Real Jenkins Request**:
```bash
curl -u "ve:ve" "http://172.18.3.50:8080/me/api/json"
```

**Jenkins Response Example**:
```json
{
  "absoluteUrl": "http://172.18.3.50:8080/user/ve",
  "description": null,
  "fullName": "ve",
  "id": "ve",
  "property": [...]
}
```

#### 5. List All Jobs

**Frontend Trigger**:
```javascript
// File: frontend/components/OperationsPanel.vue  
// Method: handleListJobs()
// Button: "📋 List All Jobs"
await jenkinsStore.fetchJobs()
```

**API Flow**:
```javascript
// Store method: fetchJobs()
const response = await fetch('/api/jobs')  // GET request
```

**Backend Processing**:
```python
# main.py
@app.get("/api/jobs")
async def list_jobs():
    jobs, error = jenkins.get_jobs()
    # Format jobs with status mapping
    job_list = []
    for job in jobs:
        status_map = {
            'blue': 'SUCCESS', 'red': 'FAILED', 
            'yellow': 'UNSTABLE', 'grey': 'PENDING'
        }
        status = status_map.get(job.get('color', 'unknown'))
        job_list.append({
            'name': job.get('name'),
            'status': status,
            'url': job.get('url'),
            'color': job.get('color')
        })
```

**Jenkins Call**:
```python
# jenkins_api.py:get_jobs()
response = self.session.get(
    'http://172.18.3.50:8080/api/json',
    headers=self.auth_header
)
# Extracts jobs array from response
```

**Real Jenkins Request**:
```bash
curl -u "ve:ve" "http://172.18.3.50:8080/api/json"
```

**Jenkins Response Example**:
```json
{
  "jobs": [
    {
      "name": "test-pipeline",
      "url": "http://172.18.3.50:8080/job/test-pipeline/",
      "color": "blue",
      "buildable": true
    },
    {
      "name": "deployment-job", 
      "url": "http://172.18.3.50:8080/job/deployment-job/",
      "color": "red",
      "buildable": true
    }
  ]
}
```

**Frontend State Update**:
```javascript
// stores/jenkins.js
this.jobsList = data.data.jobs || []
// Triggers reactive updates in:
// - Job list display
// - Job search functionality  
// - Job statistics counters
```

#### 6. Server Info

**Flow**: Button → `jenkinsStore.fetchServerInfo()` → `GET /api/server-info` → `jenkins.get_server_info()`

**Jenkins Endpoints Used**:
- `http://172.18.3.50:8080/api/json` (server info)
- `http://172.18.3.50:8080/me/api/json` (user info)

**curl Test**:
```bash
curl -u "ve:ve" "http://172.18.3.50:8080/api/json"
```

#### 7. Debug Info

**Flow**: Button → `jenkinsStore.fetchDebugInfo()` → `GET /api/debug-info` → `jenkins.get_debug_info()`

**Analyzes**:
- HTTP Response Headers (`X-Jenkins`, `X-Jenkins-Version`)  
- JSON Response Keys
- Version Detection Logic

#### 8. Get Job Detail

**Frontend Trigger**:
```javascript
// File: frontend/components/OperationsPanel.vue
// Method: handleJobDetail() 
// Button: "📋 Get Job Detail" (appears after job selection)
// Prerequisites: Job must be selected first
await jenkinsStore.fetchJobDetail(selectedJobName.value)
```

**API Flow**:
```javascript
// Store method with job name parameter
const response = await fetch(`/api/jobs/${encodeURIComponent(jobName)}`)
// Example: /api/jobs/test-pipeline
```

**Backend Processing**:
```python
# main.py
@app.get("/api/jobs/{job_name}")
async def get_job_detail(job_name: str):
    # Get both job details and configuration
    job_detail, error = jenkins.get_job_detail(job_name) 
    config_xml, config_error = jenkins.get_job_config(job_name)
```

**Jenkins Calls** (2 separate requests):
```python
# jenkins_api.py:get_job_detail()
response1 = self.session.get(
    f'http://172.18.3.50:8080/job/{job_name}/api/json',
    headers=self.auth_header
)

# jenkins_api.py:get_job_config()  
response2 = self.session.get(
    f'http://172.18.3.50:8080/job/{job_name}/config.xml',
    headers=self.auth_header
)
```

**Real Jenkins Requests**:
```bash
# Job details
curl -u "ve:ve" "http://172.18.3.50:8080/job/test-pipeline/api/json"

# Job configuration
curl -u "ve:ve" "http://172.18.3.50:8080/job/test-pipeline/config.xml"
```

**Jenkins Job Detail Response Example**:
```json
{
  "name": "test-pipeline",
  "description": "Test pipeline for deployment",
  "buildable": true,
  "color": "blue",
  "lastBuild": {
    "number": 15,
    "result": "SUCCESS", 
    "timestamp": 1703001234567,
    "url": "http://172.18.3.50:8080/job/test-pipeline/15/"
  },
  "builds": [
    {"number": 15, "result": "SUCCESS"},
    {"number": 14, "result": "FAILED"},
    {"number": 13, "result": "SUCCESS"}
  ]
}
```

**Frontend Processing & Display**:
```javascript
// stores/jenkins.js formats the data for display
const lines = []
lines.push(`**Job Details: ${jobData?.name}**`)
lines.push(`• **Description:** ${jobData?.description}`)
lines.push(`• **Buildable:** ${jobData?.buildable}`)
lines.push(`• **Status:** ${jobData?.color}`)

// Recent builds
builds.slice(0, 5).forEach(build => {
  lines.push(`• #${build.number} - ${build.result}`)
})

// Pipeline configuration (XML)
if (configXml) {
  lines.push('**Pipeline Configuration:**')
  lines.push('```xml')
  lines.push(configXml.slice(0, 2000))  // Truncated for display
  lines.push('```')
}
```

---

### Search & Selection Functions

#### 9. Search Jobs (Local Processing)

**Frontend Trigger**:
```javascript
// File: frontend/components/OperationsPanel.vue
// Input: <input v-model="searchTerm" @input="handleSearch">
// Method: handleSearch()
jenkinsStore.updateJobSearch(searchTerm.value)
```

**Processing** (No server call - local filtering):
```javascript
// stores/jenkins.js:getFilteredJobs computed property
getFilteredJobs: (state) => {
  if (!state.jobSearchTerm) {
    return state.jobsList  // Show all jobs
  }
  return state.jobsList.filter(job => 
    job.name.toLowerCase().includes(state.jobSearchTerm.toLowerCase()) ||
    job.status.toLowerCase().includes(state.jobSearchTerm.toLowerCase())
  )
}
```

**Real-time Update**: As user types, job list filters instantly without API calls.

#### 10. Select Job (Local State)

**Frontend Trigger**:
```javascript
// File: frontend/components/OperationsPanel.vue
// Click handler: @click="selectJob(job.name)"
// Visual: Job item gets 'selected' CSS class
jenkinsStore.selectJob(jobName)
```

**State Update**:
```javascript
// stores/jenkins.js:selectJob()
selectJob(jobName) {
  this.selectedJob = jobName
  // Enables "Get Job Detail" button
  // Updates UI selection highlighting
}
```

#### 11. Job Statistics (Computed)

**Processing**: Real-time computation from job list data
```javascript
// frontend/components/OperationsPanel.vue
const getJobsByStatus = (status) => {
  return jenkinsStore.jobsList.filter(job => job.status === status)
}

// Displays:
// - Total Jobs: jenkinsStore.jobsList.length
// - Success: getJobsByStatus('SUCCESS').length  
// - Failed: getJobsByStatus('FAILED').length
// - Pending: getJobsByStatus('PENDING').length
```

---

## Real-World Examples & Testing

### Development Environment Setup

**Terminal 1: Start FastAPI Backend**
```bash
cd jenkins-ui3
uvicorn main:app --reload --port 8000
# Output: INFO: Uvicorn running on http://127.0.0.1:8000
```

**Terminal 2: Start Vue.js Frontend**
```bash
cd jenkins-ui3/frontend
npm run dev
# Output: Local: http://localhost:3000/
#         Network: use --host to expose
```

### Testing Individual Components

**1. Test Backend Health**
```bash
curl http://localhost:8000/health
# Expected: {"status":"healthy","version":"2.0.0"}
```

**2. Test Jenkins Connectivity** 
```bash
# Direct Jenkins test
curl -u "ve:ve" "http://172.18.3.50:8080/api/json"

# Through backend
curl -X POST http://localhost:8000/api/connect \
  -H "Content-Type: application/json" \
  -d '{"server_url":"http://172.18.3.50:8080","username":"ve","password":"ve"}'
```

**3. Test All Operations**
```bash
# After connecting, test each endpoint
curl http://localhost:8000/api/status
curl http://localhost:8000/api/test-connection  
curl http://localhost:8000/api/jobs
curl http://localhost:8000/api/server-info
curl http://localhost:8000/api/debug-info

# Test job detail (replace 'test-pipeline' with actual job name)
curl http://localhost:8000/api/jobs/test-pipeline
```

### Browser Network Tab Examples

**Successful Connection Flow**:
```
Request URL: http://localhost:3000/api/connect
Request Method: POST
Status Code: 200 OK
Response Headers:
  access-control-allow-origin: *
  content-type: application/json
Request Payload:
  {
    "server_url": "http://172.18.3.50:8080",
    "username": "ve", 
    "password": "ve"
  }
Response:
  {
    "success": true,
    "message": "Connected successfully",
    "data": {"status": "connected"}
  }
```

**Job List Request**:
```
Request URL: http://localhost:3000/api/jobs
Request Method: GET
Status Code: 200 OK
Response:
  {
    "success": true,
    "message": "Found 3 jobs", 
    "data": {
      "jobs": [
        {"name": "job1", "status": "SUCCESS", "color": "blue"},
        {"name": "job2", "status": "FAILED", "color": "red"},
        {"name": "job3", "status": "PENDING", "color": "grey"}
      ],
      "count": 3
    }
  }
```

---

## Troubleshooting & Development

### Common Connection Issues

**1. Frontend Can't Reach Backend**
```bash
# Check if backend is running
curl http://localhost:8000/health

# Check Vite proxy configuration
# File: frontend/vite.config.js should have:
proxy: {
  '/api': {
    target: 'http://localhost:8000',
    changeOrigin: true
  }
}
```

**2. Backend Can't Reach Jenkins**
```bash
# Test direct connectivity
ping 172.18.3.50
curl -u "ve:ve" "http://172.18.3.50:8080/api/json"

# Check firewall/network access
telnet 172.18.3.50 8080
```

**3. Authentication Issues**
```bash
# Verify credentials
curl -u "ve:ve" "http://172.18.3.50:8080/me/api/json"

# Check base64 encoding (should be: dmU6dmU=)
echo -n "ve:ve" | base64
```

### Debug Information

**Frontend Console Errors**:
```javascript
// Open browser DevTools → Console
// Common errors:
// - CORS errors: Backend CORS not configured  
// - Network errors: Backend not running
// - 401 errors: Jenkins auth failed
```

**Backend Logs**:
```bash
# uvicorn shows all HTTP requests
# Look for:
INFO: 172.18.3.50:8080 - "GET /api/jobs HTTP/1.1" 200 OK
ERROR: Connection failed to Jenkins server
```

### Development Workflow

**1. Code Changes**:
```bash
# Frontend changes: Hot reload automatic
# Backend changes: uvicorn --reload restarts automatically
```

**2. Testing New Features**:
```bash
# Always test API directly first
curl -X POST http://localhost:8000/api/new-endpoint

# Then test through frontend
# Open http://localhost:3000 and use UI
```

---

## API Reference Quick Guide

### FastAPI Endpoints

| Endpoint | Method | Purpose | Jenkins Call |
|----------|--------|---------|--------------|
| `/api/connect` | POST | Connect to Jenkins | `/api/json` |
| `/api/disconnect` | DELETE | Disconnect | Session cleanup |
| `/api/status` | GET | Check connection | `is_connected()` |
| `/api/test-connection` | GET | Test connection | `/me/api/json` |
| `/api/jobs` | GET | List all jobs | `/api/json` |
| `/api/jobs/{name}` | GET | Get job details | `/job/{name}/api/json` |
| `/api/server-info` | GET | Server information | `/api/json` + `/me/api/json` |
| `/api/debug-info` | GET | Debug information | Headers analysis |
| `/health` | GET | Backend health | N/A |
| `/docs` | GET | API documentation | N/A |

### Frontend Store Methods

| Store Method | Purpose | API Call | UI Update |
|--------------|---------|----------|-----------|
| `connect()` | Connect to Jenkins | `/api/connect` | Connection status |
| `disconnect()` | Disconnect | `/api/disconnect` | Reset state |
| `testConnection()` | Test connection | `/api/test-connection` | Results panel |
| `fetchJobs()` | Get job list | `/api/jobs` | Job list + search |
| `fetchJobDetail()` | Get job details | `/api/jobs/{name}` | Job details panel |
| `fetchServerInfo()` | Get server info | `/api/server-info` | Results panel |
| `fetchDebugInfo()` | Get debug info | `/api/debug-info` | Results panel |
| `updateJobSearch()` | Filter jobs | Local only | Job list filter |
| `selectJob()` | Select job | Local only | Selection highlight |

### Jenkins API Endpoints Used

| Jenkins Endpoint | Purpose | Response |
|------------------|---------|----------|
| `/api/json` | Server + job list | Server info + jobs array |
| `/me/api/json` | Current user | User information |
| `/job/{name}/api/json` | Job details | Job info + build history |
| `/job/{name}/config.xml` | Job configuration | Pipeline XML config |

---

**This documentation provides complete traceability from every UI button click to the Jenkins server and back, with concrete examples using your specific Jenkins instance (172.18.3.50:8080, ve:ve).**