# 🐳 Docker Basics

Beginner-level Docker practice — containerizing a simple Python Flask app.  
Part of my DevOps learning journey.

## 📁 Contents

| File | Description |
|------|-------------|
| `app.py` | Simple Python Flask web app |
| `Dockerfile` | Instructions to build the Docker image |
| `docker-compose.yml` | Run the app using docker-compose |
| `requirements.txt` | Python dependencies |

## 🚀 How to Run

### Using Docker
```bash
# Build the image
docker build -t flask-app .

# Run the container
docker run -p 5000:5000 flask-app
```

### Using Docker Compose
```bash
docker-compose up
```

Then open your browser: **http://localhost:5000**

## 🛑 Stop the Container
```bash
docker-compose down
```

## 💡 Skills Covered
- Writing a Dockerfile
- Building Docker images
- Running containers
- Port mapping
- Docker Compose basics

---
*Fresher | DevOps Career Path | Learning by doing*
