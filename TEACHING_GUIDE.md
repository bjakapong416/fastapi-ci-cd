# 🎓 Teaching Guide: GitHub Actions CI/CD for FastAPI + Docker Compose

## Lesson Overview

**Duration:** 90-120 minutes  
**Prerequisites:** Docker Compose experience, GitHub basics  
**Level:** Intermediate/Advanced  

### Learning Objectives

Students will understand:
- ✅ Why CI/CD is important for production systems
- ✅ How GitHub Actions workflows are structured
- ✅ How to automate testing with pytest
- ✅ How to automatically build and push Docker images
- ✅ How to use GitHub Secrets securely
- ✅ How to monitor pipeline runs
- ✅ Troubleshooting failed builds

---

## Teaching Outline (90 minutes)

### Part 1: Introduction to CI/CD (15 minutes)

#### What is CI/CD?
```
Continuous Integration (CI)
  ↓
  Automatically test code on every push
  ↓
Continuous Deployment (CD)
  ↓
  Automatically deploy if tests pass
```

#### Without CI/CD ❌
```
Developer → Manual test → Manual build → Manual deploy
  ↓
  Time consuming, error-prone, inconsistent
```

#### With CI/CD ✅
```
Developer → Push → Auto test → Auto build → Auto deploy
  ↓
  Fast, reliable, consistent, repeatable
```

#### Real-world Example
> "Netflix deploys code hundreds of times per day using CI/CD pipelines"

### Part 2: GitHub Actions Basics (15 minutes)

#### Show: GitHub Actions Dashboard
```
1. Go to repository → Actions tab
2. Show empty state initially
3. Explain workflow triggers
4. Show available events (push, pull_request, schedule)
```

#### Key Concepts
| Concept | Meaning |
|---------|---------|
| **Workflow** | YAML file that defines automation |
| **Job** | A set of steps that run on a runner |
| **Step** | Individual task in a job |
| **Runner** | Server that executes the job |
| **Secret** | Encrypted environment variable |

#### Workflow Flow Diagram
```yaml
Trigger Event (push to main)
    ↓
Checkout code (actions/checkout)
    ↓
Setup environment (Python 3.11)
    ↓
Install dependencies (pip install)
    ↓
Run tests (pytest)
    ↓
Build Docker image (docker build)
    ↓
Push to Docker Hub (docker push)
    ↓
Success! ✅
```

### Part 3: Workflow File Walkthrough (20 minutes)

#### Show the Workflow Structure
```yaml
name: FastAPI CI/CD Pipeline
on:
  push:
    branches: [ main, develop ]
jobs:
  test: ...
  build-and-push: ...
```

#### Explain Each Section

**1. Triggers**
```yaml
on:
  push:
    branches: [ main, develop ]  # When: push to these branches
    paths:                        # Only if these files changed
      - 'main.py'
      - 'Dockerfile'
  pull_request:                   # Also run on PRs
    branches: [ main ]
```

**2. Environment Variables**
```yaml
env:
  REGISTRY: docker.io                    # Docker Hub
  IMAGE_NAME: username/fastapi-app       # Full image name
```

**3. Test Job**
```yaml
test:
  name: Test FastAPI Application
  runs-on: ubuntu-latest                # Run on Ubuntu
  
  services:                             # Services for testing
    postgres:                           # PostgreSQL for DB tests
      image: postgres:15-alpine
      env:
        POSTGRES_USER: user
```

**4. Build & Push Job**
```yaml
build-and-push:
  needs: test                           # Wait for test to pass!
  if: github.event_name == 'push'       # Only on push, not PR
```

**5. Job Dependencies**
```
test ──> build-and-push ──> deploy
        (if test passes)   (if deploy needed)
```

### Part 4: Setup GitHub Secrets (15 minutes)

#### Why Secrets?
```
❌ Don't store tokens in code:
   DATABASE_PASSWORD = "my-secret-123"    ← LEAK!

✅ Use GitHub Secrets:
   password = ${{ secrets.DB_PASSWORD }}  ← Encrypted
```

#### How to Add Secrets

**Live Demo:**
1. Go to Settings → Secrets and variables → Actions
2. Click "New repository secret"
3. Add DOCKER_USERNAME
4. Add DOCKER_PASSWORD (use token, not password!)
5. Show secrets are masked in logs

#### Where Secrets Are Used
```yaml
- name: Login to Docker Hub
  uses: docker/login-action@v2
  with:
    username: ${{ secrets.DOCKER_USERNAME }}  ← Used here
    password: ${{ secrets.DOCKER_PASSWORD }}  ← And here
```

### Part 5: Live Demo (30 minutes)

#### Step 1: Create Repository
```bash
# Create on GitHub
# Clone locally
git clone https://github.com/YOUR-USERNAME/fastapi-docker.git
cd fastapi-docker
```

#### Step 2: Copy Workflow File
```bash
# Copy .github/workflows/ci-cd.yml
# (Already provided)

git add .github/workflows/ci-cd.yml
git commit -m "Add GitHub Actions CI/CD"
git push origin main
```

#### Step 3: Watch Workflow Run
```
1. Go to GitHub repository
2. Click Actions tab
3. Click on the running workflow
4. Watch jobs execute in real-time:
   ✅ Checking out code
   ✅ Setting up Python
   ✅ Installing dependencies
   ✅ Running tests
   ✅ Building Docker image
   ✅ Pushing to Docker Hub
```

**Key moments to pause and explain:**
- When tests start: "pytest is running 14 tests..."
- When build starts: "docker build is creating the image..."
- When push starts: "image is uploading to Docker Hub..."

#### Step 4: Check Docker Hub
```
1. Go to Docker Hub
2. Click on repository
3. Show image tags:
   - latest (newest)
   - main (from main branch)
   - abc123def (commit SHA)
```

#### Step 5: Pull & Run Image
```bash
# Pull the auto-built image
docker pull username/fastapi-app:latest

# Run it
docker run -p 8000:8000 username/fastapi-app:latest

# Test
curl http://localhost:8000/health
```

### Part 6: Understanding the Test Job (15 minutes)

#### What Gets Tested

**1. Code Quality**
```bash
flake8 main.py
# Checks for syntax errors, undefined names
```

**2. API Endpoints**
```python
# Test each endpoint
client.get("/")           # ✅ Returns hello message
client.get("/health")     # ✅ Returns healthy status
client.post("/users/")    # ✅ Creates user in DB
client.get("/users/")     # ✅ Lists all users
```

**3. Docker Build**
```bash
docker build -t fastapi-test:latest .
# Verifies Dockerfile syntax and build works
```

**4. Container Startup**
```bash
docker run ...
curl http://localhost:8000/health
# Verifies container starts and responds
```

#### Show Test Output
```
PASSED test_read_root
PASSED test_health_check_status_200
PASSED test_create_user_success
PASSED test_get_users_after_create
...
14 passed in 0.45s
```

---

## Teaching Tips

### Do's ✅

1. **Live Demo Everything**
   - Don't just talk, show it
   - Let students see the workflow run
   - Point out what's happening step by step

2. **Pause at Key Moments**
   - "Watch here... the tests are running"
   - "Notice it's checking the database connection"
   - "See how it tagged the image with the commit SHA"

3. **Make It Visual**
   - Show GitHub Actions UI
   - Show Docker Hub repository
   - Show the actual image tags

4. **Encourage Questions**
   - "Why do you think we test before building?"
   - "What would happen if a test failed?"
   - "Why do we use secrets instead of passwords?"

5. **Connect to Real World**
   - "This is how all modern companies deploy code"
   - "GitHub Actions runs on Microsoft servers"
   - "Your image is now on Docker Hub, globally accessible"

### Don'ts ❌

1. **Don't go too fast**
   - Let students follow along
   - Pause to explain each step
   - Wait for workflow to complete

2. **Don't skip the secrets setup**
   - This is critical for security
   - Show why secrets are important
   - Demonstrate what happens if you leak credentials

3. **Don't just read the YAML**
   - Relate it to what's happening
   - "This line means: wait for tests to pass"
   - "This line means: use GitHub's login action"

4. **Don't assume knowledge**
   - Not all students know YAML syntax
   - Explain `${{ }}` notation
   - Explain `needs:`, `if:`, `run:` keywords

---

## Exercise for Students

### Challenge 1: Trigger the Pipeline (20 minutes)
```bash
# 1. Clone repository
git clone YOUR_REPO_URL
cd fastapi-docker

# 2. Make a small change
nano main.py  # Change a message

# 3. Commit and push
git add main.py
git commit -m "Personalize API message"
git push origin main

# 4. Watch workflow run
# Go to Actions tab and observe each step

# 5. Verify on Docker Hub
# Check that new image was pushed
```

**What they'll learn:**
- How to trigger the pipeline
- How to monitor progress
- How long CI/CD takes
- Where to find the built image

### Challenge 2: Break a Test (10 minutes)
```bash
# 1. Intentionally break something
nano main.py
# Change /health to /healthz

# 2. Push to a branch (not main)
git checkout -b test-break
git push origin test-break

# 3. Create PR to main
# Go to GitHub, create PR

# 4. Watch workflow run and FAIL
# Observe how CI catches the error

# 5. Fix it
# Change /healthz back to /health
# Push fix
# Watch workflow PASS
```

**What they'll learn:**
- How CI prevents broken code
- How to interpret error messages
- How CI helps team development

### Challenge 3: Add More Tests (15 minutes)
```bash
# 1. Open test_app.py
# 2. Add a test for a new endpoint
# 3. Push to main
# 4. Watch workflow test the new code
# 5. Verify new functionality works
```

---

## Troubleshooting During Live Demo

### If Workflow Fails
```
1. Check the workflow logs
2. Click on the failed job
3. Expand the failed step
4. Read the error message
5. Explain what went wrong

Common issues:
- Secrets not configured → "Docker Hub login failed"
- Code has syntax error → "Linting failed"
- Test failed → "API returned wrong status"
```

### If It's Taking Too Long
```
1. Explain what's happening
   "Building Docker image (5-10 minutes typically)"
2. Show previous successful run
3. Continue with explanation
4. Come back to it later
```

### If Network Issues
```
1. Use pre-recorded example run
2. Show Docker Hub repo with images
3. Demonstrate pulling the image locally
4. Explain what CI/CD would do next
```

---

## Talking Points

### "Why GitHub Actions?"
- ✅ Free for public repos
- ✅ Integrated with GitHub (no extra tools)
- ✅ 2000 free minutes per month
- ✅ Easy YAML syntax
- ✅ Thousands of pre-built actions

### "Why test automatically?"
- ✅ Catch bugs before production
- ✅ Prevent broken code from deploying
- ✅ Save hours of manual testing
- ✅ Document expected behavior (tests = docs)

### "Why push to Docker Hub?"
- ✅ Centralized registry
- ✅ Easy to deploy anywhere
- ✅ Version control (multiple tags)
- ✅ Free for public images

### "Why secrets?"
- ✅ Prevents credential leaks
- ✅ Encrypts sensitive data
- ✅ Different values per environment
- ✅ Industry standard practice

---

## Slide Suggestions

### Slide 1: What is CI/CD?
```
Continuous Integration
  - Test on every push
  - Catch bugs early
  
Continuous Deployment  
  - Auto deploy if tests pass
  - Faster releases
```

### Slide 2: Without vs With CI/CD
```
❌ Manual Process: Days to deploy, many errors

✅ Automated: Minutes to deploy, fewer errors
```

### Slide 3: GitHub Actions Flow
```
[Push Code]
    ↓
[Test] → ✅ Pass → [Build] → [Push] → Done
          ❌ Fail → Stop (prevent deploy)
```

### Slide 4: Workflow Components
```
Trigger: Push to main
    ↓
Job 1: Test
    ↓
Job 2: Build (depends on Job 1)
    ↓
Success!
```

### Slide 5: Secrets Management
```
❌ Don't:         ✅ Do:
password="123"    ${{ secrets.PASSWORD }}
DATABASE_URL=...  ${{ secrets.DB_URL }}
```

---

## Assessment Questions

### After the lesson, students should answer:

1. **What triggers the CI/CD pipeline?**
   - Answer: Push to main/develop branch

2. **Why do we run tests before building?**
   - Answer: Catch bugs early, prevent bad code deploy

3. **What does "needs: test" mean in build-and-push?**
   - Answer: Build only runs if tests pass

4. **Where are secrets stored?**
   - Answer: GitHub Secrets (encrypted, not in code)

5. **How many images are created per push?**
   - Answer: One image with multiple tags (latest, main, sha, etc)

6. **Can you see the DOCKER_PASSWORD in logs?**
   - Answer: No, GitHub masks secrets

7. **What happens if pytest fails?**
   - Answer: Workflow stops, no image is pushed

---

## Follow-up Activities

### Week 1 (Today): GitHub Actions Setup
- ✅ Create workflow
- ✅ Setup secrets
- ✅ Run first pipeline
- ✅ Verify image on Docker Hub

### Week 2: Expand Testing
- Add more unit tests
- Test error scenarios
- Add integration tests
- Improve code coverage

### Week 3: Add Deployment
- Deploy to staging server
- Test in staging environment
- Add manual approval step
- Deploy to production

### Week 4: Monitoring
- Add health checks
- Monitor logs
- Set up alerts
- Review performance

---

## Resources for Students

### Links
- GitHub Actions Docs: https://docs.github.com/en/actions
- Docker Hub: https://hub.docker.com
- FastAPI Docs: https://fastapi.tiangolo.com/
- Pytest Docs: https://docs.pytest.org/

### Files
- `.github/workflows/ci-cd.yml` - The workflow file
- `test_app.py` - Unit tests for FastAPI
- `CI-CD_SETUP.md` - Setup instructions
- `Dockerfile` - Container definition
- `docker-compose.yml` - Multi-container setup

---

## Success Criteria

✅ Students understand basic CI/CD concepts  
✅ Students can setup GitHub Actions workflow  
✅ Students can add Docker Hub secrets  
✅ Students can trigger and monitor pipeline  
✅ Students can verify images on Docker Hub  
✅ Students can pull and run auto-built images  
✅ Students can interpret workflow logs  
✅ Students understand job dependencies  

---

## Time Breakdown

| Part | Duration | Activity |
|------|----------|----------|
| 1. Intro | 15 min | CI/CD concepts |
| 2. Basics | 15 min | GitHub Actions UI |
| 3. Walkthrough | 20 min | Explain workflow |
| 4. Secrets | 15 min | Setup GitHub Secrets |
| 5. Live Demo | 30 min | Create & run pipeline |
| 6. Tests | 15 min | Explain testing |
| 7. Q&A | 10 min | Answer questions |
| **Total** | **120 min** | **Full lesson** |

---

**Ready to teach! Good luck! 🚀**

Any questions? Check the workflow file comments or refer to GitHub Actions documentation.
