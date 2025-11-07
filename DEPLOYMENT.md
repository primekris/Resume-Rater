# Resume Rater - Deployment Guide for Render

This guide will walk you through deploying your Resume Rater application to Render using GitHub.

## Prerequisites

- A GitHub account
- A Render account (free tier available at https://render.com)

---

## Step 1: Prepare Your GitHub Repository

### 1.1 Initialize Git Repository (if not already done)

```bash
git init
git add .
git commit -m "Initial commit: Resume Rater application"
```

### 1.2 Create a New Repository on GitHub

1. Go to https://github.com/new
2. Enter a repository name (e.g., `resume-rater`)
3. Choose visibility (Public or Private)
4. Click "Create repository"

### 1.3 Push Code to GitHub

```bash
git remote add origin https://github.com/YOUR_USERNAME/resume-rater.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` with your GitHub username.

---

## Step 2: Set Up Render

### 2.1 Sign Up or Log In to Render

1. Go to https://render.com
2. Sign up or log in
3. Connect your GitHub account when prompted

### 2.2 Create a New Web Service

1. From your Render dashboard, click **"New +"** → **"Web Service"**
2. Click **"Connect Account"** to link your GitHub (if not already connected)
3. Find your `resume-rater` repository and click **"Connect"**

---

## Step 3: Configure the Web Service

Fill in the following settings:

### Basic Settings

- **Name**: `resume-rater` (or any name you prefer)
- **Region**: Choose the region closest to you
- **Branch**: `main`
- **Root Directory**: (leave blank)
- **Runtime**: `Python 3`

### Build & Deploy Settings

- **Build Command**:
  ```bash
  pip install -r requirements.txt && python -m spacy download en_core_web_sm
  ```

- **Start Command**:
  ```bash
  gunicorn --bind=0.0.0.0:$PORT --workers=2 --timeout=120 app:app
  ```

### Instance Type

- Select **Free** (or choose a paid plan for better performance)

---

## Step 4: Configure Environment Variables

Click on **"Advanced"** and add the following environment variables:

### Required Variables

1. **SESSION_SECRET**
   - Click "Generate" to auto-generate a secure secret
   - Or manually enter a random string (e.g., `your-secret-key-here`)

### Setting Up Environment Variables:

```
Key: SESSION_SECRET
Value: [auto-generated or your secret]
```

---

## Step 5: Deploy Your Application

1. Click **"Create Web Service"** at the bottom
2. Render will start building your application
3. Wait for the build to complete (typically 2-5 minutes)
4. Once deployed, you'll see a green "Live" status

### Your Application URL

Your app will be available at:
```
https://resume-rater.onrender.com
```
(Replace `resume-rater` with your chosen service name)

---

## Step 6: Verify Deployment

1. Click on your service URL
2. You should see the Resume Rater homepage
3. Try uploading a sample resume to test functionality

### Testing Checklist

- [ ] Homepage loads correctly
- [ ] Dark/Light mode toggle works
- [ ] File upload (drag-and-drop and click) works
- [ ] Resume analysis returns results
- [ ] All sections display properly (scores, charts, recommendations)
- [ ] Job description matching works (optional field)

---

## Step 7: Updating Your Application

Whenever you make changes to your code:

### 7.1 Push Changes to GitHub

```bash
git add .
git commit -m "Description of your changes"
git push origin main
```

### 7.2 Automatic Deployment

Render automatically deploys when you push to GitHub! 

- Watch the deployment progress in your Render dashboard
- The new version will be live once the build completes

---

## Troubleshooting

### Build Fails

**Issue**: Build command fails

**Solution**: 
- Check the build logs in Render dashboard
- Ensure `requirements.txt` is up to date
- Verify Python version compatibility

### Application Crashes

**Issue**: App shows "Service Unavailable"

**Solution**:
- Check the **Logs** tab in Render dashboard
- Ensure all environment variables are set
- Verify the start command is correct

### File Upload Errors

**Issue**: "File too large" or upload fails

**Solution**:
- Maximum file size is 16MB
- Ensure file is in PDF, DOCX, or TXT format
- Check browser console for errors

---

## Performance Optimization

### Free Tier Considerations

- Free tier instances spin down after 15 minutes of inactivity
- First request after inactivity may take 30-60 seconds to wake up
- Consider upgrading to a paid plan for production use

### Recommended Upgrades

For production use, consider:
- **Starter Plan** ($7/month): No spin-down, faster performance
- **Custom Domain**: Add your own domain name
- **Persistent Disk**: For storing user data (if implementing user accounts)

---

## Custom Domain Setup (Optional)

1. Go to your service in Render dashboard
2. Click **"Settings"** → **"Custom Domain"**
3. Add your domain name
4. Follow DNS configuration instructions
5. Wait for SSL certificate to provision (automatic)

---

## Monitoring & Logs

### View Logs

1. Go to your Render dashboard
2. Click on your service
3. Navigate to **"Logs"** tab
4. View real-time application logs

### Metrics

- Check **"Metrics"** tab for:
  - Response times
  - Memory usage
  - CPU usage
  - Request volume

---

## Security Best Practices

### Environment Variables

- ✅ Never commit API keys to GitHub
- ✅ Use environment variables for all secrets
- ✅ Regenerate SESSION_SECRET periodically


---

## Cost Estimation

### Free Tier
- **Cost**: $0/month
- **Limitations**: 
  - Spins down after inactivity
  - 750 hours/month (enough for small projects)
  - Shared resources

### Paid Plans

- **Starter**: $7/month - Always on, better performance
- **Standard**: $25/month - Higher specs, faster response
- **Pro**: $85/month - Production-grade performance


---

## Support & Resources

### Render Documentation
- https://render.com/docs

### Render Community
- https://community.render.com

### GitHub Repository Issues
- Create issues in your repository for bugs and feature requests

---

## Next Steps

After successful deployment:

1. ✅ Share your application URL with users
2. ✅ Set up monitoring and alerts
3. ✅ Consider adding analytics (Google Analytics, etc.)
4. ✅ Implement user feedback collection
5. ✅ Plan feature enhancements

---

## Updating Dependencies

When adding new Python packages:

1. Update locally:
   ```bash
   pip install package-name
   pip freeze > requirements.txt
   ```

2. Commit and push:
   ```bash
   git add requirements.txt
   git commit -m "Add new package"
   git push origin main
   ```

3. Render will automatically rebuild with new dependencies

---

## Backup & Recovery

### Database Backup (if you add database later)
- Render provides automatic daily backups
- Manual backups available via dashboard

### Code Backup
- Your code is backed up on GitHub
- Keep local copies as well
- Tag releases for important versions:
  ```bash
  git tag -a v1.0 -m "First production release"
  git push origin v1.0
  ```

---

## Conclusion

Your Resume Rater application is now live on Render! 🎉

**Application Features:**
- ✅ ATS Compatibility Scoring
- ✅ Skill Gap Analysis
- ✅ Content Quality Checks
- ✅ Job Description Matching
- ✅ Detailed Recommendations
- ✅ Dark/Light Mode
- ✅ Interactive Charts

For questions or issues, check the logs in Render dashboard or review the application code.

**Happy deploying!** 🚀
