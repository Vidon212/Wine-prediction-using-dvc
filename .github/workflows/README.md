# GitHub Actions Workflows

This directory contains CI/CD workflows for the Wine Quality Prediction project.

## Workflows

### 1. CI - Continuous Integration & Training (`ci.yml`)

**Triggers:**
- Push to `main` or `develop` branches
- Pull requests to `main`
- Manual workflow dispatch

**Jobs:**
- **test-and-train**: 
  - Checks out code
  - Sets up Python environment
  - Installs dependencies
  - Pulls data with DVC
  - **Trains model automatically** (Continuous Training)
  - Uploads model artifacts
  - Generates training reports
  
- **lint**:
  - Runs code quality checks with flake8
  - Checks formatting with black

**Artifacts:**
- Trained models (30 days retention)
- MLflow experiment data
- Training logs (7 days retention)
- Training reports

### 2. CD - Continuous Deployment (`cd.yml`)

**Triggers:**
- Push to `main` branch
- Version tags (`v*`)
- Manual workflow dispatch

**Jobs:**
- **deploy**:
  - Trains production model
  - Pushes models to DVC remote
  - Uploads models to S3
  - Creates GitHub releases for tags
  - Generates deployment summary

- **notify**:
  - Sends deployment notifications

**Features:**
- Automated production deployments
- Model versioning with tags
- S3 backup of models
- GitHub release creation

### 3. Model Testing (`model-testing.yml`)

**Triggers:**
- Weekly schedule (Sundays at 00:00 UTC)
- Manual workflow dispatch

**Jobs:**
- **test-model**:
  - Validates model training
  - Tests prediction functionality
  - Verifies model artifacts
  - Generates test reports

**Purpose:**
- Regular model validation
- Performance monitoring
- Automated testing

## Required Secrets

Configure these secrets in your GitHub repository settings:

```
AWS_ACCESS_KEY_ID       - AWS access key for S3/DVC
AWS_SECRET_ACCESS_KEY   - AWS secret key for S3/DVC
AWS_REGION             - AWS region (e.g., us-east-1)
MODEL_BUCKET           - S3 bucket name for model storage (optional)
```

### Setting up secrets:
1. Go to repository Settings → Secrets and variables → Actions
2. Click "New repository secret"
3. Add each secret with its value

## Workflow Features

### ✅ Continuous Training
- Models are automatically trained on every push
- Training happens in isolated CI environment
- Ensures reproducibility

### ✅ Artifact Management
- Models stored as GitHub artifacts
- 30-day retention for models
- 7-day retention for logs

### ✅ DVC Integration
- Automatic data pulling from S3
- Model versioning with DVC
- Remote storage sync

### ✅ MLflow Tracking
- Experiment tracking in CI
- Metrics logged automatically
- Model registry integration

## Usage

### Trigger CI manually:
```bash
# Via GitHub UI: Actions → CI → Run workflow
```

### Trigger CD manually:
```bash
# Via GitHub UI: Actions → CD → Run workflow
```

### Create a release:
```bash
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0
```

### View workflow runs:
```bash
# Via GitHub UI: Actions tab
```

## Monitoring

- **Workflow Status**: Check the Actions tab in GitHub
- **Artifacts**: Download from workflow run pages
- **Logs**: View detailed logs for each step
- **Reports**: Download training/test reports from artifacts

## Troubleshooting

### DVC Pull Fails
- Verify AWS credentials are set correctly
- Check S3 bucket permissions
- Ensure DVC remote is configured

### Model Training Fails
- Check Python dependencies
- Verify data is available
- Review training logs

### Deployment Issues
- Verify secrets are configured
- Check S3 bucket access
- Review deployment logs

## Best Practices

1. **Always test locally first** before pushing
2. **Use feature branches** for development
3. **Tag releases** for production deployments
4. **Monitor workflow runs** regularly
5. **Review artifacts** after each run
6. **Keep secrets secure** and rotate regularly

## Next Steps

1. Configure required secrets in GitHub
2. Push code to trigger CI workflow
3. Monitor training in Actions tab
4. Download and review model artifacts
5. Create releases for production deployments
