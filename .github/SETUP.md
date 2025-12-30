# GitHub Actions Setup Guide

This guide will help you configure GitHub Actions for your Wine Prediction project.

## Prerequisites

- GitHub repository created
- AWS account with S3 bucket for DVC storage
- AWS credentials (Access Key ID and Secret Access Key)

## Step 1: Configure GitHub Secrets

GitHub Actions workflows require AWS credentials to access your DVC remote storage.

### Add Secrets to Your Repository:

1. Go to your GitHub repository
2. Click **Settings** → **Secrets and variables** → **Actions**
3. Click **New repository secret**
4. Add the following secrets:

| Secret Name | Description | Example |
|------------|-------------|---------|
| `AWS_ACCESS_KEY_ID` | Your AWS access key ID | `AKIAIOSFODNN7EXAMPLE` |
| `AWS_SECRET_ACCESS_KEY` | Your AWS secret access key | `wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY` |
| `AWS_REGION` | AWS region for your S3 bucket | `us-east-1` |
| `MODEL_BUCKET` | (Optional) S3 bucket for model storage | `mlops-wine-models` |

### How to Get AWS Credentials:

```bash
# If you have AWS CLI configured
aws configure list

# Or create new credentials in AWS Console:
# 1. Go to IAM → Users → Your User → Security Credentials
# 2. Create Access Key
# 3. Download and save the credentials
```

## Step 2: Verify Workflows

Check that all workflow files are present:

```bash
ls -la .github/workflows/
```

You should see:
- ✅ `ci.yml` - Continuous Integration & Training
- ✅ `cd.yml` - Continuous Deployment
- ✅ `model-testing.yml` - Scheduled Model Testing
- ✅ `README.md` - Workflow documentation

## Step 3: Push to GitHub

```bash
# Add all files
git add .

# Commit changes
git commit -m "Add GitHub Actions workflows for CI/CD"

# Push to GitHub (this will trigger CI workflow)
git push origin main
```

## Step 4: Monitor Workflow Execution

1. Go to your GitHub repository
2. Click the **Actions** tab
3. You should see the CI workflow running
4. Click on the workflow run to see details

## Step 5: Review Artifacts

After the workflow completes:

1. Go to the workflow run page
2. Scroll down to **Artifacts** section
3. Download artifacts:
   - `wine-model-{sha}` - Trained model files
   - `training-report-{sha}` - Training summary
   - `training-logs-{sha}` - Detailed logs

## Workflow Triggers

### CI Workflow (ci.yml)
**Automatically runs on:**
- Push to `main` or `develop` branches
- Pull requests to `main`

**Manual trigger:**
```bash
# Via GitHub UI: Actions → CI → Run workflow
```

### CD Workflow (cd.yml)
**Automatically runs on:**
- Push to `main` branch
- Version tags (e.g., `v1.0.0`)

**Manual trigger:**
```bash
# Via GitHub UI: Actions → CD → Run workflow
```

**Create a release:**
```bash
git tag -a v1.0.0 -m "Release version 1.0.0"
git push origin v1.0.0
```

### Model Testing Workflow (model-testing.yml)
**Automatically runs:**
- Weekly on Sundays at 00:00 UTC

**Manual trigger:**
```bash
# Via GitHub UI: Actions → Model Testing → Run workflow
```

## Troubleshooting

### ❌ "DVC pull failed"
**Solution:**
- Verify AWS credentials are correct in GitHub Secrets
- Check S3 bucket permissions
- Ensure DVC remote is configured correctly

### ❌ "Module not found" errors
**Solution:**
- Verify `requirements.txt` is up to date
- Check Python version in workflow (currently 3.10)

### ❌ "Permission denied" on S3
**Solution:**
- Check IAM user permissions
- Ensure S3 bucket policy allows access
- Verify bucket name is correct

### ❌ Workflow doesn't trigger
**Solution:**
- Check branch names match workflow configuration
- Verify workflow files are in `.github/workflows/`
- Check workflow syntax with GitHub Actions validator

## Testing Locally

Before pushing, test your code locally:

```bash
# Pull data
make pull

# Train model
make train

# Make predictions
make predict

# Check for issues
python -m flake8 .
python -m black --check .
```

## Best Practices

1. **Test locally first** - Always test before pushing
2. **Use feature branches** - Don't push directly to main
3. **Review workflow logs** - Check for warnings or errors
4. **Monitor artifacts** - Verify models are being saved
5. **Rotate credentials** - Update AWS keys periodically
6. **Use tags for releases** - Create semantic version tags

## Continuous Training

The CI workflow includes **continuous training**, which means:

✅ Every push to main/develop trains a new model  
✅ Models are automatically versioned with commit SHA  
✅ Training metrics are logged to MLflow  
✅ Model artifacts are uploaded to GitHub  
✅ Training is reproducible across runs  

## Next Steps

1. ✅ Configure GitHub Secrets
2. ✅ Push code to trigger workflows
3. ✅ Monitor workflow execution
4. ✅ Download and review artifacts
5. ✅ Set up MLflow tracking server (optional)
6. ✅ Configure deployment targets (optional)

## Additional Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [DVC Documentation](https://dvc.org/doc)
- [MLflow Documentation](https://mlflow.org/docs/latest/index.html)
- [AWS S3 Documentation](https://docs.aws.amazon.com/s3/)

## Support

If you encounter issues:
1. Check workflow logs in GitHub Actions
2. Review the troubleshooting section above
3. Check `.github/workflows/README.md` for detailed workflow documentation
4. Open an issue in the repository

---

**Happy MLOps! 🚀**
