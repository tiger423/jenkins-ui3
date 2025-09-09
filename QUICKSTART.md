# Jenkins POC - Quick Start Reference

## 🚀 30-Second Setup

```bash
# Option 1: Automated (Windows)
start-dev.bat

# Option 2: Automated (Unix/macOS)  
./start-dev.sh

# Option 3: Manual
pip install -r requirements.txt && cd frontend && npm install && cd ..
uvicorn main:app --reload --port 8000 &
cd frontend && npm run dev
```

## 🌐 URLs

| Service | URL | Purpose |
|---------|-----|---------|
| **Vue.js UI** | http://localhost:3000 | Main Interface |
| **FastAPI** | http://localhost:8000 | API Backend |
| **API Docs** | http://localhost:8000/docs | Interactive API |

## ⚡ Essential Commands

```bash
# Health check
curl http://localhost:8000/health

# Test setup
python test_migration.py

# Stop servers
Ctrl+C (in each terminal)

# Troubleshoot ports
netstat -tulpn | grep :8000
netstat -tulpn | grep :3000
```

## 🔌 Default Jenkins Config

```
URL: http://172.18.3.50:8080
User: ve
Pass: ve
```

## 📂 Key Files

- `main.py` - FastAPI backend
- `frontend/App.vue` - Main Vue component
- `frontend/stores/jenkins.js` - State management
- `jenkins_api.py` - Jenkins API client (unchanged)

## 🐛 Quick Fixes

```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall
cd frontend && rm -rf node_modules && npm install

# Clear caches
npm cache clean --force
pip cache purge

# Different ports
uvicorn main:app --port 8001
npm run dev -- --port 3001
```

## 📖 More Info

- **Full Setup**: [SETUP.md](SETUP.md)
- **Architecture**: [CLAUDE.md](CLAUDE.md)
- **Compare Legacy**: `streamlit run jenkins_ui.py`