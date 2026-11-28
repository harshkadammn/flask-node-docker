# Flask + Express Docker Assignment

A simple full-stack form application with a Node.js/Express frontend and a Python/Flask backend. Docker Compose runs both services on the same bridge network.

## Project structure

```text
flask-node-docker/
├── frontend/
│   ├── public/
│   │   ├── index.html
│   │   └── style.css
│   ├── server.js
│   ├── package.json
│   ├── Dockerfile
│   └── .dockerignore
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── Dockerfile
│   └── .dockerignore
├── docker-compose.yaml
├── .gitignore
└── README.md
```

## How it works

1. The browser loads the form from the Express frontend on port 3000.
2. On submission, browser JavaScript sends JSON to Express at `/submit`.
3. Express forwards that JSON to Flask at `http://backend:5000/process`.
4. `backend` is the Docker Compose service name. Docker's internal DNS resolves it to the Flask container.
5. Flask validates and processes the data, then returns JSON through Express to the browser.

## Prerequisites

- Docker Desktop installed and running
- Docker Hub account (only needed for publishing images)
- Git (only needed for GitHub upload)

## Run locally with Docker Compose

1. Open a terminal in the project root.
2. In `docker-compose.yaml`, replace `YOUR_DOCKERHUB_USERNAME` with your Docker Hub username. This is needed for the image-publishing steps; local builds also work with a valid image name.
3. Build and start both services:

```bash
docker compose up --build -d
```

4. Open **http://localhost:3000** and submit the form.
5. Check running containers and logs:

```bash
docker compose ps
docker compose logs -f
```

6. Stop the application:

```bash
docker compose down
```

The Flask backend is also mapped to **http://localhost:5000** for direct testing. The frontend itself uses `http://backend:5000`, not `localhost`, because requests from one container to another must use the Compose service name.

## Publish both images to Docker Hub

First log in:

```bash
docker login
```

Build and tag the images (replace the username):

```bash
docker build -t YOUR_DOCKERHUB_USERNAME/flask-backend:1.0 ./backend
docker build -t YOUR_DOCKERHUB_USERNAME/express-frontend:1.0 ./frontend
```

Push them:

```bash
docker push YOUR_DOCKERHUB_USERNAME/flask-backend:1.0
docker push YOUR_DOCKERHUB_USERNAME/express-frontend:1.0
```

The `image:` entries in `docker-compose.yaml` are already named for these tags. For a fresh deployment on another machine, change each service from `build:` to `image:` (or keep both if you want Compose to build locally).

## Push source code to GitHub

Create an empty repository on GitHub, then run these commands from the project root:

```bash
git init
git add .
git commit -m "Build Flask and Express app with Docker Compose"
git branch -M main
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/YOUR_REPOSITORY.git
git push -u origin main
```

Do not commit `node_modules`, virtual environments, `.env` files, or editor settings. The `.gitignore` file excludes these.

## Useful checks

```bash
docker compose ps
docker compose logs frontend
docker compose logs backend
docker images
```

Test the Flask health endpoint in a browser at **http://localhost:5000/health**.

## Notes

- This is an educational demo. Form submissions are validated and printed in backend logs; they are not saved to a database.
- `depends_on` controls startup order but does not guarantee that Flask is ready before Express receives a request. The frontend reports a useful error if the backend is temporarily unavailable.
- Never publish passwords, API keys, or other secrets in GitHub.
