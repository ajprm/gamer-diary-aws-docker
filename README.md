# 🎮 Gamer Diary on AWS with Docker

A game review web app split into **two containerized services** (Flask frontend + Flask API) and deployed on **two EC2 instances** in AWS, with the backend **isolated from the internet** and reachable only through the frontend.

<p align="center">
  <img src="https://github.com/user-attachments/assets/1d958b15-016b-4d45-bfcf-e9589f776e0a" width="85%"/>
</p>

---

## 🏗️ Architecture

```
            Internet
               │  :8080
     ┌─────────▼─────────┐        private network         ┌──────────────────┐
     │  Frontend (EC2)   │ ─────────────────────────────▶ │  Backend (EC2)   │
     │  Flask + proxy    │        :25000 (VPC only)       │  Flask REST API  │
     │  sg-gamer-frontend│                                │  sg-gamer-backend│
     └───────────────────┘                                └──────────────────┘
```

| Component | Tech | Role |
|---|---|---|
| **Frontend** | Flask, HTML/CSS/JS | Serves the UI and acts as a **server-side proxy** (`/api/proxy/*`) to the backend |
| **Backend** | Flask REST API | Game catalog and reviews (`GET /api/games`, `GET/POST /api/reviews`) |
| **Containers** | Docker, Docker Compose | One image per service, consistent locally and in the cloud |
| **Network security** | AWS Security Groups | Backend accepts port `25000` **only from the frontend's security group** |
| **Compute** | 2 × EC2 `t3.micro` (Ubuntu) | One instance per service |

## 🔐 Why a proxy?

The browser can't reach the backend's **private IP**, and exposing the backend publicly would defeat the isolation. So the browser only talks to the frontend, and the frontend calls the backend over the VPC's private network:

```
Browser ──▶ frontend /api/proxy/games ──▶ backend /api/games (private IP)
```

The backend's security group allows inbound `25000` **only from `sg-gamer-frontend`**, so nothing else on the internet can reach it.

## 📸 Screenshots

| Review modal | Reviewed badge |
|---|---|
| <img src="https://github.com/user-attachments/assets/e15b93c3-e86c-47dd-ae57-76c28dd4dafc"/> | <img src="https://github.com/user-attachments/assets/a3dbe3c3-5109-4a2f-906c-ab632c594524"/> |

## 🚀 Run locally

```bash
git clone https://github.com/ajprm/gamer-diary-aws-docker.git
cd gamer-diary-aws-docker
docker compose up --build
```

Open `http://localhost:8080`. In Compose, the backend is only exposed inside the Docker network, mirroring the AWS setup.

## ☁️ Deploy on AWS (summary)

1. **Security groups**
   - `sg-gamer-frontend`: inbound `8080` from anywhere, `22` for SSH
   - `sg-gamer-backend`: inbound `25000` **only from `sg-gamer-frontend`**, `22` for SSH
2. **Launch two EC2 instances** (Ubuntu, `t3.micro`), one per security group
3. **On each instance**: install Docker and Git, clone the repo
4. **Backend**
   ```bash
   cd backend && docker build -t gamer-backend .
   docker run -d --restart always -p 25000:25000 gamer-backend
   ```
5. **Frontend**: point it to the backend's **private IP**
   ```bash
   cd frontend && docker build -t gamer-frontend .
   docker run -d --restart always -p 8080:8080 \
     -e BACKEND_URL=http://<BACKEND_PRIVATE_IP>:25000 gamer-frontend
   ```
6. Open `http://<FRONTEND_PUBLIC_IP>:8080`

## 🧩 Challenges and how I solved them

- **SSH timeouts**: my public IP changed between sessions while the security group still allowed the old one. Fixed by updating the inbound rule (`My IP`).
- **Container stuck in `Restarting`**: `docker logs` showed a `ModuleNotFoundError`. Fixed a typo (`import request` → `requests`) and added `requests` to the frontend image.
- **Frontend couldn't reach the backend**: the browser was calling the backend's private IP directly, which is impossible from outside the VPC. **Refactored to a server-side proxy pattern**, which also keeps the backend fully private.

## 📁 Structure

```
├── backend/            # Flask REST API + Dockerfile
├── frontend/           # Flask proxy, templates, static files + Dockerfile
└── docker-compose.yml  # Local setup mirroring the AWS network isolation
```

## 🧰 Stack

Python · Flask · JavaScript · Docker · Docker Compose · AWS (EC2, VPC, Security Groups)

---

Built for a cloud computing course at Universidade Presbiteriana Mackenzie (2025). Reviews are stored in memory, so they reset when the backend restarts.
