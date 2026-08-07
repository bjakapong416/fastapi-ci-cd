# 🚀 GitHub Actions CI/CD Setup Guide (FastAPI + Docker Compose)

## Overview

นี่คือ CI/CD pipeline สำหรับ FastAPI application ที่ทำการ:

```
Code Push
    ↓
Run Tests (pytest)
    ↓
Build Docker Image
    ↓
Push to Docker Hub
    ↓
(Optional) Deploy to Server
    ↓
Slack Notification
```

---

## Phase 1: Create GitHub Repository

### Step 1.1: Initialize Git
```bash
# If not already initialized
git init
git add .
git commit -m "Initial commit: FastAPI with CI/CD"
```

### Step 1.2: Create GitHub Repository
1. Go to https://github.com/new
2. Name: `fastapi-docker` (or your preferred name)
3. Make it **Public** (for free CI/CD)
4. Click "Create repository"

### Step 1.3: Push to GitHub
```bash
git remote add origin https://github.com/YOUR-USERNAME/fastapi-docker.git
git branch -M main
git push -u origin main
```

---

## Phase 2: Setup Docker Hub Credentials

### Step 2.1: Create Docker Hub Access Token
1. Go to https://hub.docker.com/settings/security
2. Click "New Access Token"
3. Name: `github-actions`
4. Permissions: **Read, Write, Delete**
5. Copy the token (save it somewhere safe!)

**Note:** Use this token, NOT your Docker Hub password!

### Step 2.2: Add GitHub Secrets
1. Go to your GitHub repository
2. Click **Settings** → **Secrets and variables** → **Actions**
3. Click **"New repository secret"**

**Add two secrets:**

#### Secret 1: DOCKER_USERNAME
```
Name: DOCKER_USERNAME
Value: your-docker-username
```

#### Secret 2: DOCKER_PASSWORD
```
Name: DOCKER_PASSWORD
Value: your-docker-token (from step 2.1)
```

✅ Your secrets are now saved securely!

---

## Phase 3: Prepare Your Code

### Step 3.1: Ensure requirements.txt is Updated
```bash
# Your requirements.txt should include:
pip freeze > requirements.txt
```

**Typical requirements:**
```
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlalchemy==2.0.23
psycopg2-binary==2.9.9
pytest==7.4.3
httpx==0.25.2
```

### Step 3.2: Add GitHub Actions Workflow
The workflow file should be at: `.github/workflows/ci-cd.yml`

**Provided jobs:**
1. **test** - Run pytest and test Docker build
2. **build-and-push** - Build and push to Docker Hub
3. **security-scan** - (Optional) Scan image vulnerabilities
4. **deploy** - (Optional) Deploy to server
5. **summary** - Print summary and Slack notification

---

## Phase 4: Trigger the Pipeline

### Option 1: Push Code
```bash
# Make a small change to main.py
git add .
git commit -m "Update API"
git push origin main
```

### Option 2: Watch the Workflow

1. Go to your GitHub repository
2. Click **Actions** tab
3. You'll see the workflow running
4. Click on the workflow to see details

**Expected flow:**
```
✅ Checkout code
✅ Set up Python 3.11
✅ Install dependencies
✅ Lint code
✅ Test API endpoints
✅ Test Docker build
✅ Test Docker image
✅ Set up Docker Buildx
✅ Log in to Docker Hub
✅ Build and push Docker image
✅ Print Summary
```

---

## Phase 5: Verify Docker Image

### Step 5.1: Check Docker Hub
1. Go to https://hub.docker.com
2. Login to your account
3. Click **Repositories**
4. Click on **fastapi-app**
5. You should see tags:
   - `latest` - Most recent version
   - `main` - From main branch
   - `abc123def456` - Commit SHA
   - `develop` - From develop branch (if you push to develop)

### Step 5.2: Pull & Run Your Image
```bash
# Pull the latest image
docker pull your-docker-username/fastapi-app:latest

# Run with Docker Compose (using the image from Docker Hub)
docker-compose up -d

# Test the API
curl http://localhost:8000/health
curl http://localhost:8000/docs
```

---

## Workflow Jobs Explained

### Job 1: Test
```
⏱️ Time: ~3-5 minutes

Steps:
  1. Checkout code
  2. Setup Python 3.11
  3. Install dependencies
  4. Run linting (flake8)
  5. Test API endpoints
  6. Test Docker build
  7. Run container and check health
```

**What it tests:**
- Python syntax errors
- Code quality
- FastAPI endpoint responses
- Database operations
- Docker image builds
- Container starts successfully

### Job 2: Build & Push
```
⏱️ Time: ~5-10 minutes (requires Job 1 to pass)

Steps:
  1. Setup Docker Buildx
  2. Login to Docker Hub
  3. Extract metadata
  4. Build Docker image
  5. Push to Docker Hub with tags
```

**What it does:**
- Builds optimized Docker image
- Tags with commit SHA and branch name
- Uploads to Docker Hub
- Creates multiple tags for easy access

### Job 3: Security Scan (Optional)
```
⏱️ Time: ~2-3 minutes (requires Job 2)

Steps:
  1. Run Trivy vulnerability scanner
  2. Upload results to GitHub Security tab
```

**What it does:**
- Scans Docker image for vulnerabilities
- Reports on GitHub Security tab
- Identifies outdated packages

### Job 4: Deploy (Optional)
```
⏱️ Time: ~2-3 minutes (requires Job 2)

Steps:
  1. SSH to server
  2. Pull latest code
  3. Pull latest Docker image
  4. Update docker-compose.yml
  5. Restart services
  6. Verify health check
```

**Requirements:**
- Server credentials (SSH key, host, user)
- Add to GitHub Secrets:
  - `SERVER_HOST`
  - `SERVER_USER`
  - `SERVER_SSH_KEY`

### Job 5: Summary
```
⏱️ Time: ~1 minute (runs after test & build-and-push)

Steps:
  1. Print pipeline summary
  2. Show image tags and URLs
  3. Send Slack notification (optional)
```

---

## Branches & Automatic Triggers

### Main Branch (`main`)
```
Trigger: Push to main
Actions:
  ✅ Run all tests
  ✅ Build Docker image
  ✅ Push with tag "latest"
  ✅ (Optional) Deploy to production
```

### Develop Branch (`develop`)
```
Trigger: Push to develop
Actions:
  ✅ Run all tests
  ✅ Build Docker image
  ✅ Push with tag "develop"
  ❌ DO NOT deploy
```

### Staging Branch (`staging`)
```
Trigger: Push to staging
Actions:
  ✅ Run all tests
  ✅ Build Docker image
  ✅ Push with tag "staging"
  ✅ (Optional) Deploy to staging server
```

### Pull Requests
```
Trigger: Create PR to main or develop
Actions:
  ✅ Run all tests
  ❌ DO NOT build/push image
  ✅ Results shown in PR
```

---

## Understanding the Workflow File

### Triggers
```yaml
on:
  push:
    branches: [ main, develop, staging ]
    paths:                          # Only run if these files change
      - 'main.py'
      - 'requirements.txt'
      - 'Dockerfile'
      - 'docker-compose.yml'
  pull_request:
    branches: [ main, develop ]
```

### Environment Variables
```yaml
env:
  REGISTRY: docker.io              # Docker Hub
  IMAGE_NAME: ${{ secrets.DOCKER_USERNAME }}/fastapi-app  # Your image name
```

### Jobs Dependencies
```yaml
needs: test                # Build only if test passes
if: github.event_name == 'push'  # Only on push, not on PR
```

### Secrets Used
```
${{ secrets.DOCKER_USERNAME }}    # Your Docker Hub username
${{ secrets.DOCKER_PASSWORD }}    # Your Docker Hub token
${{ secrets.SLACK_WEBHOOK }}      # (Optional) For notifications
${{ secrets.SERVER_HOST }}        # (Optional) For deployment
${{ secrets.SERVER_USER }}        # (Optional) For deployment
${{ secrets.SERVER_SSH_KEY }}     # (Optional) For deployment
```

---

## Testing Locally

Before pushing to GitHub, test locally:

### Run Tests Locally
```bash
# Install test dependencies
pip install pytest httpx

# Run tests
pytest test_app.py -v

# Expected output:
# ✅ test_read_root
# ✅ test_health_check_status_200
# ✅ test_create_user_success
# ✅ test_get_users_empty
# ✅ ... more tests
```

### Build Docker Image Locally
```bash
# Build
docker build -t fastapi-app:test .

# Run
docker run -p 8000:8000 \
  -e DATABASE_URL="postgresql://user:password@db:5432/mydb" \
  fastapi-app:test

# Test (in another terminal)
curl http://localhost:8000/health
```

### Test with Docker Compose
```bash
# Start services
docker-compose up -d

# Wait for startup
sleep 10

# Test
curl http://localhost:8000/health
curl http://localhost:8000/docs

# View logs
docker-compose logs web

# Stop
docker-compose down
```

---

## Troubleshooting

### Pipeline Fails: "Secrets not found"
**Solution:**
- Go to Settings → Secrets and variables → Actions
- Verify both DOCKER_USERNAME and DOCKER_PASSWORD exist
- Check values are correct (no extra spaces)

### Build Fails: "Login failed"
**Solution:**
- Check DOCKER_PASSWORD is a token, not password
- Create new token if needed: https://hub.docker.com/settings/security
- Update the secret in GitHub

### Tests Fail Locally but Pass in CI
**Solution:**
- CI uses PostgreSQL, tests might use SQLite
- Run tests with PostgreSQL:
  ```bash
  docker-compose up -d db
  sleep 5
  DATABASE_URL=postgresql://user:password@localhost:5432/mydb pytest test_app.py
  docker-compose down
  ```

### Docker Image Push Fails
**Solution:**
- Check image tag is lowercase
- Check repository name matches: `your-docker-username/fastapi-app`
- Check DOCKER_USERNAME is lowercase
- Try manual push: `docker push your-docker-username/fastapi-app:latest`

### Workflow Doesn't Trigger
**Solution:**
- Check workflow file is in `.github/workflows/ci-cd.yml`
- Check branch name matches (main, develop, staging)
- Check modified files match `paths:` section
- Make a dummy commit: `git commit --allow-empty -m "Trigger workflow"`

---

## GitHub Actions UI Navigation

### View Workflow Run
1. Go to **Actions** tab
2. Click on the workflow name
3. Click on the specific run
4. Click on a job to see details
5. Expand steps to see full logs

### Check Secrets
1. Go to **Settings**
2. Click **Secrets and variables**
3. Click **Actions**
4. You'll see your secret names (values hidden for security)

### View Artifacts
1. Go to completed workflow run
2. Scroll down to see "Artifacts"
3. Download if any files were saved

### Skip a Job
To skip a job in a run:
- Edit the workflow file
- Add `if: false` to the job

---

## Best Practices

✅ **DO:**
- Test locally before pushing
- Use descriptive commit messages
- Keep secrets secure (never in code)
- Review workflow logs on failures
- Tag releases with version numbers
- Monitor Docker image size
- Keep dependencies updated

❌ **DON'T:**
- Put secrets in code or commits
- Push to main without testing
- Use production passwords in environment
- Build too frequently (wastes resources)
- Ignore security scan warnings
- Leave old images on Docker Hub

---

## Next Steps

1. ✅ Setup GitHub Actions workflow
2. ✅ Add Docker Hub secrets
3. ✅ Push code to GitHub
4. ✅ Watch workflow run
5. ✅ Verify image on Docker Hub
6. ✅ Pull and run image locally
7. 🔄 Make changes and repeat!

---

## Reference URLs

**Dashboard:**
- GitHub Actions: https://github.com/YOUR-USERNAME/fastapi-docker/actions
- Docker Hub: https://hub.docker.com/r/your-docker-username/fastapi-app

**Docs:**
- GitHub Actions: https://docs.github.com/en/actions
- Docker: https://docs.docker.com/
- FastAPI: https://fastapi.tiangolo.com/

**Workflow Status:**
- See all workflow runs: Actions tab in GitHub
- See specific run: Click on the run
- See job details: Click on a job
- See step logs: Click on a step

---

## Quick Commands

```bash
# Trigger a new workflow run
git commit --allow-empty -m "Trigger workflow"
git push

# View latest workflow run
# Go to: GitHub Actions tab → Latest run

# Pull latest image
docker pull your-docker-username/fastapi-app:latest

# Run latest image
docker run -p 8000:8000 your-docker-username/fastapi-app:latest

# View image info
docker images your-docker-username/fastapi-app

# Delete local image
docker rmi your-docker-username/fastapi-app:latest
```

---

**Happy CI/CD-ing! 🚀**

For questions or issues, check the GitHub Actions logs!
