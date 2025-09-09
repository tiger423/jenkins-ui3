# Jenkins POC - Vue.js + FastAPI Edition

Modern web-based GUI for managing Jenkins jobs, built with Vue.js 3 frontend and FastAPI backend.

## 🚀 Quick Start

**Automated Setup (Recommended):**

```bash
# Windows
start-dev.bat

# Unix/macOS
chmod +x start-dev.sh && ./start-dev.sh
```

**Manual Setup:**

```bash
# Install dependencies
pip install -r requirements.txt
cd frontend && npm install && cd ..

# Terminal 1: Start backend
uvicorn main:app --reload --port 8000

# Terminal 2: Start frontend  
cd frontend && npm run dev
```

## 📱 Access Points

- **Frontend UI**: http://localhost:3000 (Vue.js interface)
- **Backend API**: http://localhost:8000 (FastAPI with docs)  
- **API Documentation**: http://localhost:8000/docs (Interactive Swagger UI)

## 📋 Features

- ✅ **Modern Architecture**: Vue.js 3 + Composition API + Pinia state management
- ✅ **REST API**: FastAPI backend with automatic documentation
- ✅ **Real-time Updates**: Reactive UI with notifications
- ✅ **Mobile Responsive**: Works on desktop and mobile devices
- ✅ **Feature Parity**: All original Streamlit functionality preserved
- ✅ **Easy Development**: Hot-reload for both frontend and backend

## 🔧 Jenkins Operations

- 🔍 Test Jenkins connection
- 📋 List all Jenkins jobs
- ℹ️ Get server information  
- 🐛 Debug connection details
- 📄 View detailed job information
- ⚙️ Inspect job configurations

## 📚 Documentation

- **[Complete Setup Guide](SETUP.md)** - Detailed installation and running instructions
- **[Architecture Guide](CLAUDE.md)** - Technical documentation and migration notes

## 🔄 Migration from Streamlit

This is **Version 2.0** - a complete rewrite of the original Streamlit application:

- **v1.0 (Legacy)**: Streamlit monolithic app → Run with `streamlit run jenkins_ui.py`
- **v2.0 (Current)**: Vue.js + FastAPI microservices → Run with scripts above

## 🛠️ Default Configuration

```
Jenkins Server: http://172.18.3.50:8080
Test Credentials: username="ve", password="ve"
Backend Port: 8000
Frontend Port: 3000
```

## 🔍 Quick Test

```bash
# Test backend health
curl http://localhost:8000/health

# Run migration verification
python test_migration.py
```

## 📞 Troubleshooting

Common issues and solutions are covered in the [Setup Guide](SETUP.md#-troubleshooting).

For detailed technical information, see [CLAUDE.md](CLAUDE.md).

---

**Enterprise SSD Test Program - Jenkins Integration POC (Vue.js + FastAPI)**