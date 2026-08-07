# 🚀 FastAPI + Docker Compose + GitHub Actions CI/CD

ชุดสอบ CI/CD ที่สมบูรณ์สำหรับ FastAPI application พร้อม Docker Compose orchestration

---

## 📦 What's Included

```
fastapi-ci-cd/
├── .github/workflows/
│   └── ci-cd.yml                    ⭐ GitHub Actions CI/CD Pipeline
├── main.py                          📝 FastAPI Application
├── test_app.py                      ✅ Unit Tests (14 tests)
├── requirements.txt                 📦 Python Dependencies
├── Dockerfile                       🐳 Docker Container Setup
├── docker-compose.yml               🚀 Multi-container Orchestration
├── CI-CD_SETUP.md                   📖 Setup Instructions for Students
├── TEACHING_GUIDE.md                🎓 Teaching Guide for Instructors
└── FASTAPI_CI_CD_README.md          📄 This File
```

---

## ✨ Key Features

### GitHub Actions Workflow
- ✅ Automatically run tests on every push
- ✅ Build Docker image on successful tests
- ✅ Push to Docker Hub automatically
- ✅ Support multiple branches (main, develop, staging)
- ✅ Security scanning (Trivy vulnerability scanner)
- ✅ Optional deployment to server
- ✅ Slack notifications
- ✅ Beautiful workflow logs

### FastAPI Application
- ✅ 3 main endpoints (/health, /users, /users/{id})
- ✅ PostgreSQL database integration
- ✅ SQLAlchemy ORM
- ✅ Pydantic validation
- ✅ Error handling
- ✅ Interactive API docs (/docs)

### Testing
- ✅ 14 comprehensive unit tests
- ✅ Test endpoints, database, error handling
- ✅ PostgreSQL test service in CI
- ✅ pytest framework
- ✅ Code quality linting (flake8)

### Docker Setup
- ✅ Multi-container setup (FastAPI, PostgreSQL, pgAdmin)
- ✅ Health checks
- ✅ Volume persistence
- ✅ Service dependencies
- ✅ Network isolation

---

## 🎯 Quick Start

### Step 1: Setup Repository
```bash
# Create GitHub repository
# Go to https://github.com/new

# Clone locally
git clone https://github.com/YOUR-USERNAME/fastapi-docker.git
cd fastapi-docker

# Copy all files from this directory
```

### Step 2: Add GitHub Secrets
```
Go to: Settings → Secrets and variables → Actions

Add secrets:
- DOCKER_USERNAME (your Docker Hub username)
- DOCKER_PASSWORD (your Docker Hub token, not password!)
```

### Step 3: Push to GitHub
```bash
git add .
git commit -m "Add FastAPI with CI/CD"
git push origin main
```

### Step 4: Watch Pipeline Run
```
1. Go to Actions tab
2. Click on the running workflow
3. Watch each job execute
4. See Docker image pushed to Docker Hub
```

---

## 📚 Documentation

### For Students
**Read:** `CI-CD_SETUP.md`

Includes:
- Step-by-step setup instructions
- How to configure GitHub Secrets
- How to trigger and monitor pipelines
- Troubleshooting guide
- Docker Hub image verification
- Pulling and running auto-built images

### For Teachers
**Read:** `TEACHING_GUIDE.md`

Includes:
- 90-minute lesson plan
- Live demo walkthrough
- Teaching tips and tricks
- Exercise ideas
- Assessment questions
- Troubleshooting advice
- Time breakdown

---

## 🔄 Workflow Overview

### When You Push Code
```
1. GitHub detects push
   ↓
2. Checkout code
   ↓
3. Setup Python 3.11
   ↓
4. Install dependencies
   ↓
5. Run linting (flake8)
   ↓
6. Run tests (pytest) - 14 tests
   ↓
   ✅ IF PASS → Continue to build
   ❌ IF FAIL → Stop here, notify user
   ↓
7. Test Docker build locally
   ↓
8. Build Docker image
   ↓
9. Login to Docker Hub
   ↓
10. Push image with tags:
    - latest
    - main (or branch name)
    - commit-sha
   ↓
11. (Optional) Deploy to server
    ↓
12. (Optional) Send Slack notification
```

### Jobs & Dependencies
```
                    ┌─────────────┐
                    │    test     │
                    │  (required) │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │build-and-   │
                    │   push      │
                    │ (waits ^)   │
                    └──────┬──────┘
                           │
         ┌─────────────────┼─────────────────┐
         │                 │                 │
    ┌────▼──────┐  ┌──────▼──────┐  ┌──────▼──────┐
    │  security │  │   deploy    │  │   summary   │
    │   scan    │  │  (optional) │  │  (always)   │
    └───────────┘  └─────────────┘  └─────────────┘
```

---

## 🧪 Testing

### Run Tests Locally
```bash
# Install test dependencies
pip install pytest httpx

# Run all tests
pytest test_app.py -v

# Run specific test
pytest test_app.py::TestCreateUser -v

# Show coverage
pytest test_app.py --cov=main
```

### Test Classes

| Class | Tests |
|-------|-------|
| `TestRootEndpoint` | 2 tests - Root endpoint |
| `TestHealthEndpoint` | 2 tests - Health check |
| `TestCreateUser` | 4 tests - User creation |
| `TestGetUsers` | 3 tests - List users |
| `TestErrorHandling` | 2 tests - Error scenarios |
| `TestDatabase` | 1 test - Database connection |

**Total: 14 tests**

### Test Coverage
```
✅ API endpoints (happy path)
✅ Input validation (Pydantic)
✅ Error handling (404, 422)
✅ Database operations (create, read)
✅ Error scenarios (duplicate email)
✅ Response formats
```

---

## 🐳 Docker Compose Services

### Service 1: FastAPI Web
```
Service: web
Image: Built from Dockerfile
Port: 8000:8000
Environment: DATABASE_URL
Depends: postgres service
```

**Endpoints:**
- `GET /` - Hello message
- `GET /health` - Health check
- `POST /users/` - Create user
- `GET /users/` - List users
- `GET /docs` - Interactive API docs
- `GET /redoc` - API documentation

### Service 2: PostgreSQL
```
Service: db
Image: postgres:15-alpine
Port: 5432:5432
Credentials: user/password
Database: mydb
Volume: postgres_data (persistent)
```

### Service 3: pgAdmin (Optional)
```
Service: pgadmin
Image: dpage/pgadmin4:latest
Port: 5050:80
Email: admin@example.com
Password: admin123
```

---

## 🔐 GitHub Secrets Setup

### Required Secrets

#### DOCKER_USERNAME
```
Value: your-docker-username (lowercase)
Used for: Docker Hub login
```

#### DOCKER_PASSWORD
```
Value: Docker Hub Access Token (NOT password)
How to create:
  1. Go to https://hub.docker.com/settings/security
  2. Click "New Access Token"
  3. Name it "github-actions"
  4. Copy the token
```

### Optional Secrets

#### SLACK_WEBHOOK
```
Value: Slack webhook URL
Used for: Slack notifications after build
Source: Slack App → Incoming Webhooks
```

#### SERVER_HOST
```
Value: your-server-ip-or-domain
Used for: SSH deployment
Example: 192.168.1.100 or api.example.com
```

#### SERVER_USER
```
Value: ssh-username
Used for: SSH authentication
Example: ubuntu, root, ec2-user
```

#### SERVER_SSH_KEY
```
Value: Private SSH key (full content)
Used for: SSH authentication
Security: NEVER commit this to code
```

---

## 📊 Workflow Matrix

### Branches Behavior

| Branch | Trigger | Build | Push | Deploy |
|--------|---------|-------|------|--------|
| `main` | ✅ Push | ✅ Yes | ✅ Yes (latest tag) | ✅ Production |
| `develop` | ✅ Push | ✅ Yes | ✅ Yes (develop tag) | ❌ No |
| `staging` | ✅ Push | ✅ Yes | ✅ Yes (staging tag) | ✅ Staging |
| `feature/*` | ❌ No | - | - | - |
| PR to main | ✅ Yes | ✅ Yes | ❌ No | ❌ No |

### Tag Naming

```
latest          ← Always latest (main branch)
main            ← From main branch
develop         ← From develop branch
staging         ← From staging branch
abc123def456    ← Full commit SHA
abc123def       ← Short commit SHA
v1.0.0          ← Version tag (if tagged)
```

---

## 🛠️ Troubleshooting

### Workflow Won't Start
```
Check:
1. Workflow file at .github/workflows/ci-cd.yml
2. Branch name matches trigger (main, develop, staging)
3. Modified files match paths: section
```

### Tests Fail in CI but Pass Locally
```
Reasons:
1. Different database (PostgreSQL vs SQLite)
2. Environment variables not set
3. Timing issues (database not ready)

Solution:
1. Test with PostgreSQL: docker-compose up -d db
2. Set DATABASE_URL before running tests
3. Add small delay before tests
```

### Docker Build Fails
```
Check:
1. Dockerfile syntax is valid
2. All COPY paths exist
3. requirements.txt is up to date
4. No large files excluded in .dockerignore
```

### Docker Hub Login Fails
```
Check:
1. DOCKER_USERNAME is lowercase
2. DOCKER_PASSWORD is token, not password
3. Token hasn't expired (create new if needed)
4. Secrets are configured in GitHub
```

### Image Not Appearing in Docker Hub
```
Check:
1. Workflow completed successfully
2. Build and push job passed
3. Check Docker Hub repository
4. Try manual: docker push username/image:tag
```

---

## 📈 Monitoring & Logs

### GitHub Actions UI
```
1. Go to Actions tab
2. Click on workflow run
3. Click on job
4. Click on step to expand logs
5. Search for specific text in logs
```

### View Logs for Specific Job
```
- test: Python tests, linting output
- build-and-push: Docker build logs
- deploy: SSH/deployment logs
- summary: Summary and image tags
```

### Check Image on Docker Hub
```
1. Go to hub.docker.com
2. Login
3. Click Repositories
4. Click your image name
5. See all tags and when pushed
```

---

## 🚀 Next Steps After This Lesson

### Short Term (Week 1-2)
- ✅ Setup GitHub Actions workflow
- ✅ Configure Docker Hub secrets
- ✅ Push code and watch pipeline
- ✅ Pull and run auto-built images
- ✅ Make code changes and trigger pipeline

### Medium Term (Week 3-4)
- 📝 Add more comprehensive tests
- 📝 Add database migration tests
- 📝 Setup staging environment
- 📝 Add manual approval for production
- 📝 Monitor image size optimization

### Long Term (Week 5+)
- 🔧 Add Kubernetes deployment
- 🔧 Setup monitoring and alerts
- 🔧 Add performance testing
- 🔧 Integrate with Slack/Teams
- 🔧 Setup automatic scaling

---

## 📖 Learning Resources

### GitHub Actions
- Official Docs: https://docs.github.com/en/actions
- Workflow Syntax: https://docs.github.com/en/actions/using-workflows/workflow-syntax-for-github-actions
- Available Actions: https://github.com/marketplace?type=actions

### Docker
- Docker Docs: https://docs.docker.com/
- Docker Compose: https://docs.docker.com/compose/
- Best Practices: https://docs.docker.com/develop/dev-best-practices/

### FastAPI
- FastAPI Docs: https://fastapi.tiangolo.com/
- Tutorial: https://fastapi.tiangolo.com/tutorial/
- Advanced: https://fastapi.tiangolo.com/advanced/

### Testing
- Pytest: https://docs.pytest.org/
- FastAPI Testing: https://fastapi.tiangolo.com/advanced/testing-events/
- SQLAlchemy Testing: https://docs.sqlalchemy.org/

---

## 🎯 Learning Outcomes

After completing this lesson, students should be able to:

✅ **Understand CI/CD Concepts**
- What is continuous integration and deployment
- Why it matters for production systems
- Benefits over manual processes

✅ **Work with GitHub Actions**
- Create and modify workflows
- Understand job dependencies
- Use environment variables and secrets
- Monitor workflow runs

✅ **Build Docker Images Automatically**
- Trigger image builds on code push
- Tag images appropriately
- Push to Docker Hub
- Pull and run images locally

✅ **Write Tests**
- Create pytest test cases
- Test FastAPI endpoints
- Test database operations
- Test error handling

✅ **Use GitHub Secrets**
- Store credentials securely
- Use secrets in workflows
- Prevent credential leaks
- Understand secret encryption

✅ **Troubleshoot Issues**
- Read workflow logs
- Diagnose failures
- Fix common problems
- Prevent future issues

---

## 📋 Checklist for Teachers

Before teaching:
- [ ] Extract all files
- [ ] Read CI-CD_SETUP.md
- [ ] Read TEACHING_GUIDE.md
- [ ] Test workflow locally
- [ ] Create test GitHub repo
- [ ] Setup Docker Hub account
- [ ] Create GitHub Secrets
- [ ] Run first workflow successfully
- [ ] Prepare demonstration
- [ ] Print reference cards

During lesson:
- [ ] Show GitHub Actions UI
- [ ] Explain workflow file
- [ ] Setup secrets live
- [ ] Trigger workflow
- [ ] Watch it run
- [ ] Show Docker Hub results
- [ ] Run built image locally
- [ ] Answer questions

After lesson:
- [ ] Collect student feedback
- [ ] Note what was confusing
- [ ] Update lesson for next time
- [ ] Assign follow-up exercises
- [ ] Plan next lesson

---

## 🎓 Checklist for Students

After the lesson, you should be able to:
- [ ] Create GitHub Actions workflow
- [ ] Configure GitHub Secrets
- [ ] Push code and trigger pipeline
- [ ] Monitor workflow execution
- [ ] Find image on Docker Hub
- [ ] Pull auto-built image
- [ ] Run image in Docker Compose
- [ ] Modify code and re-trigger
- [ ] Interpret workflow logs
- [ ] Explain CI/CD benefits

---

## 💡 Tips & Tricks

### Make Workflow Faster
- Cache pip packages
- Use smaller base images (alpine)
- Exclude unnecessary files (.dockerignore)
- Parallel jobs when possible

### Make Tests More Reliable
- Use PostgreSQL test service
- Add small sleep before tests
- Clean up database between tests
- Use fixtures for setup/teardown

### Keep Images Small
- Use multi-stage builds
- Remove build dependencies
- Use alpine base images
- Minimize layers

### Debug Workflow Issues
- Add `set -x` to see commands
- Use `echo` statements for debugging
- Save logs as artifacts
- Test locally first before pushing

---

## 📞 Support

### Common Questions

**Q: Why does it take 5-10 minutes?**
A: Building Docker image takes time. Cache helps future builds.

**Q: Can I skip tests and just build?**
A: No, and you shouldn't! Tests catch bugs early.

**Q: What if I need to deploy to a specific server?**
A: Add SSH deployment job with server credentials.

**Q: How much does this cost?**
A: GitHub Actions is free for public repos (2000 free minutes/month).

**Q: Can I use other Docker registries?**
A: Yes! ECR, GCP Container Registry, etc. Just modify login action.

---

## 📝 License & Attribution

This CI/CD pipeline is provided as educational material for teaching DevOps and cloud practices.

Feel free to modify, extend, and share with your students!

---

**Let's automate! 🚀**

Questions? Check the docs or the workflow comments!
