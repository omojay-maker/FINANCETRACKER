# Deployment Guide

This guide will help you deploy your Finance Tracker application to the internet.

## Option 1: Render (Recommended - Free Tier Available)

### Steps:

1. **Create a GitHub Repository**
   - Go to [GitHub](https://github.com) and create a new repository
   - Push your code to GitHub:
     ```bash
     git init
     git add .
     git commit -m "Initial commit"
     git branch -M main
     git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
     git push -u origin main
     ```

2. **Deploy on Render**
   - Go to [Render](https://render.com) and sign up/login
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Configure:
     - **Name**: finance-tracker (or any name)
     - **Environment**: Python 3
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `python run.py`
   - Click "Create Web Service"
   - Your app will be live at: `https://your-app-name.onrender.com`

3. **Set Environment Variables (Optional)**
   - In Render dashboard, go to "Environment"
   - Add `SECRET_KEY` with a random string (for session security)

---

## Option 2: Railway (Free Tier Available)

### Steps:

1. **Push to GitHub** (same as above)

2. **Deploy on Railway**
   - Go to [Railway](https://railway.app) and sign up/login
   - Click "New Project" → "Deploy from GitHub repo"
   - Select your repository
   - Railway will auto-detect Python and deploy
   - Your app will be live at: `https://your-app-name.up.railway.app`

3. **Set Environment Variables**
   - Go to "Variables" tab
   - Add `PORT` (Railway sets this automatically)
   - Add `SECRET_KEY` with a random string

---

## Option 3: PythonAnywhere (Free Tier Available)

### Steps:

1. **Sign up** at [PythonAnywhere](https://www.pythonanywhere.com)

2. **Upload your code**
   - Go to "Files" tab
   - Upload all your project files
   - Or use Git: `git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git`

3. **Set up Web App**
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose "Manual configuration" → Python 3.10
   - Edit WSGI file:
     ```python
     import sys
     path = '/home/YOUR_USERNAME/YOUR_PROJECT'
     if path not in sys.path:
         sys.path.append(path)
     
     from api.app import app
     
     if __name__ == "__main__":
         app.run()
     ```

4. **Configure Static Files**
   - In Web tab, add static file mappings:
     - URL: `/static/` → Directory: `/home/YOUR_USERNAME/YOUR_PROJECT/static/`

5. **Reload** your web app

---

## Option 4: Heroku (Paid, but Popular)

### Steps:

1. **Install Heroku CLI** from [heroku.com](https://devcenter.heroku.com/articles/heroku-cli)

2. **Login and create app**:
   ```bash
   heroku login
   heroku create your-app-name
   ```

3. **Deploy**:
   ```bash
   git push heroku main
   ```

4. **Set environment variables**:
   ```bash
   heroku config:set SECRET_KEY=your-secret-key-here
   ```

---

## Important Notes:

1. **Data Persistence**: The current setup uses JSON files which won't persist on most free hosting platforms. Consider:
   - Using a database (PostgreSQL, MongoDB) for production
   - Using cloud storage for JSON files

2. **Security**: 
   - Change `SECRET_KEY` to a secure random string
   - Don't commit sensitive data to Git

3. **File Paths**: Make sure file paths work in the cloud environment

4. **CORS**: The app has CORS enabled, which is good for web deployment

---

## Quick Deploy Commands (Render/Railway)

After setting up, you can update your app by:
```bash
git add .
git commit -m "Update app"
git push
```

The platform will automatically redeploy your app.

---

## Troubleshooting

- **Import errors**: Make sure all dependencies are in `requirements.txt`
- **Port errors**: Make sure your app uses `os.environ.get('PORT', 5000)`
- **Static files not loading**: Check static folder configuration
- **Database errors**: JSON files might not persist - consider using a real database

