"""
FastAPI Backend for Jenkins POC
Replaces Streamlit with modern REST API + Vue.js frontend
"""
from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional, Any
import os
from jenkins_api import jenkins

# Initialize FastAPI app
app = FastAPI(
    title="Jenkins POC API",
    description="REST API for Jenkins Integration POC",
    version="2.0.0"
)

# CORS middleware for development
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, specify exact origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pydantic models for request/response
class ConnectRequest(BaseModel):
    server_url: str
    username: str
    password: str

class ApiResponse(BaseModel):
    success: bool
    message: str
    data: Optional[Any] = None

# API Routes

@app.post("/api/connect", response_model=ApiResponse)
async def connect_jenkins(request: ConnectRequest):
    """Connect to Jenkins server"""
    try:
        success, message = jenkins.connect(
            request.server_url,
            request.username, 
            request.password
        )
        
        if success:
            return ApiResponse(
                success=True,
                message="Connected successfully",
                data={"status": "connected"}
            )
        else:
            return ApiResponse(
                success=False,
                message=f"Connection failed: {message}"
            )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.delete("/api/disconnect", response_model=ApiResponse)
async def disconnect_jenkins():
    """Disconnect from Jenkins server"""
    try:
        jenkins.disconnect()
        return ApiResponse(
            success=True,
            message="Disconnected successfully",
            data={"status": "disconnected"}
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/status", response_model=ApiResponse)
async def get_connection_status():
    """Get current connection status"""
    try:
        is_connected = jenkins.is_connected()
        return ApiResponse(
            success=True,
            message="Status retrieved",
            data={
                "connected": is_connected,
                "status": "Connected" if is_connected else "Not connected"
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/test-connection", response_model=ApiResponse)
async def test_connection():
    """Test Jenkins connection"""
    try:
        if not jenkins.is_connected():
            return ApiResponse(
                success=False,
                message="Not connected to Jenkins server"
            )
        
        success, result = jenkins.test_connection()
        return ApiResponse(
            success=success,
            message="Connection test completed",
            data=result
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/jobs", response_model=ApiResponse)
async def list_jobs():
    """List all Jenkins jobs"""
    try:
        if not jenkins.is_connected():
            return ApiResponse(
                success=False,
                message="Not connected to Jenkins server"
            )
        
        jobs, error = jenkins.get_jobs()
        if error:
            return ApiResponse(
                success=False,
                message=f"Failed to get jobs: {error}"
            )
        
        # Format jobs similar to Streamlit version
        job_list = []
        for job in jobs or []:
            name = job.get('name', 'Unknown')
            color = job.get('color', 'unknown')
            status_map = {
                'blue': 'SUCCESS', 'red': 'FAILED', 'yellow': 'UNSTABLE',
                'grey': 'PENDING', 'disabled': 'DISABLED', 'aborted': 'ABORTED'
            }
            status = status_map.get(color.replace('_anime', ''), color.upper())
            job_list.append({
                'name': name,
                'status': status,
                'color': color,
                'url': job.get('url', '')
            })
        
        return ApiResponse(
            success=True,
            message=f"Found {len(job_list)} jobs",
            data={
                'jobs': job_list,
                'count': len(job_list)
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/jobs/{job_name}", response_model=ApiResponse)
async def get_job_detail(job_name: str):
    """Get detailed information for a specific job"""
    try:
        if not jenkins.is_connected():
            return ApiResponse(
                success=False,
                message="Not connected to Jenkins server"
            )
        
        job_detail, error = jenkins.get_job_detail(job_name)
        if error:
            return ApiResponse(
                success=False,
                message=f"Failed to get job details: {error}"
            )
        
        # Also get job configuration
        config_xml, config_error = jenkins.get_job_config(job_name)
        
        return ApiResponse(
            success=True,
            message="Job details retrieved",
            data={
                'job_detail': job_detail,
                'config_xml': config_xml,
                'config_error': config_error
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/server-info", response_model=ApiResponse)
async def get_server_info():
    """Get Jenkins server information"""
    try:
        if not jenkins.is_connected():
            return ApiResponse(
                success=False,
                message="Not connected to Jenkins server"
            )
        
        info, error = jenkins.get_server_info()
        if error:
            return ApiResponse(
                success=False,
                message=f"Failed to get server info: {error}"
            )
        
        return ApiResponse(
            success=True,
            message="Server info retrieved",
            data=info
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/debug-info", response_model=ApiResponse)
async def get_debug_info():
    """Get Jenkins debug information"""
    try:
        if not jenkins.is_connected():
            return ApiResponse(
                success=False,
                message="Not connected to Jenkins server"
            )
        
        debug_info, error = jenkins.get_debug_info()
        if error:
            return ApiResponse(
                success=False,
                message=f"Failed to get debug info: {error}"
            )
        
        return ApiResponse(
            success=True,
            message="Debug info retrieved",
            data=debug_info
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# Serve frontend static files
@app.get("/")
async def serve_index():
    """Serve the Vue.js frontend"""
    frontend_path = os.path.join(os.path.dirname(__file__), "frontend", "index.html")
    if os.path.exists(frontend_path):
        return FileResponse(frontend_path)
    else:
        return {"message": "Frontend not built yet. Please run 'npm run build' in the frontend directory."}

# Mount static files for frontend assets
if os.path.exists("frontend"):
    app.mount("/frontend", StaticFiles(directory="frontend"), name="frontend")

# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "version": "2.0.0"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )