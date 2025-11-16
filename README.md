# PixsEnhancer - Django App-ads.txt Server

A simple, fast Django web application that properly serves your `app-ads.txt` file for AdMob verification. Optimized for easy deployment on PythonAnywhere.

## ✨ Features

- ✅ Serves app-ads.txt at root domain (e.g., `yourdomain.com/app-ads.txt`)
- ✅ Correct content-type headers (`text/plain`)
- ✅ Caching enabled for better performance
- ✅ Clean, modern homepage showing app-ads.txt status
- ✅ Pre-configured for PythonAnywhere deployment
- ✅ Lightweight and fast

## 📋 Your App-ads.txt Configuration

Your app-ads.txt file contains:
```
google.com, pub-7766892205717735, DIRECT, f08c47fec0942fa0
```

This will be automatically served at `/app-ads.txt` on your domain.

## 🚀 Quick Start (Local Development)

1. **Install Python 3.8+** (if not already installed)

2. **Create a virtual environment:**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

5. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

6. **Verify it works:**
   - Open browser to `http://localhost:8000`
   - Check `http://localhost:8000/app-ads.txt` to see your app-ads.txt content

## 🌐 Deploy to PythonAnywhere (Step-by-Step)

### Step 1: Sign Up & Upload Code

1. Go to [PythonAnywhere](https://www.pythonanywhere.com/) and create a free account
2. Go to the **Files** tab
3. Upload your project files or clone from Git:
   ```bash
   cd ~
   git clone <your-repo-url> pixsenhancer_web
   cd pixsenhancer_web
   ```

### Step 2: Create Virtual Environment

1. Go to the **Consoles** tab
2. Start a new **Bash console**
3. Run these commands:
   ```bash
   cd ~/pixsenhancer_web
   python3.10 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

### Step 3: Configure Web App

1. Go to the **Web** tab
2. Click **Add a new web app**
3. Choose **Manual configuration** (not Django wizard)
4. Select **Python 3.10**

### Step 4: Set Up WSGI File

1. In the **Web** tab, click on the WSGI configuration file link
2. Delete all content and replace with:
   ```python
   import os
   import sys

   # Add your project directory to the sys.path
   path = '/home/YOUR_USERNAME/pixsenhancer_web'
   if path not in sys.path:
       sys.path.insert(0, path)

   # Set environment variable to tell Django where settings are
   os.environ['DJANGO_SETTINGS_MODULE'] = 'pixsenhancer.settings'

   # Activate virtual environment
   activate_this = '/home/YOUR_USERNAME/pixsenhancer_web/venv/bin/activate_this.py'
   
   # Load the Django application
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()
   ```
   **⚠️ Important:** Replace `YOUR_USERNAME` with your actual PythonAnywhere username!

### Step 5: Configure Static Files

In the **Web** tab, scroll to **Static files** section:
- URL: `/static/`
- Directory: `/home/YOUR_USERNAME/pixsenhancer_web/staticfiles/`

### Step 6: Set Environment Variables (Optional but Recommended)

In the **Web** tab, scroll to **Environment variables**:
- `DJANGO_SECRET_KEY`: Generate a new secret key (use [this tool](https://djecrety.ir/))
- `DJANGO_DEBUG`: Set to `False` for production

### Step 7: Collect Static Files & Migrate

Go back to your **Bash console**:
```bash
cd ~/pixsenhancer_web
source venv/bin/activate
python manage.py collectstatic --noinput
python manage.py migrate
```

### Step 8: Configure Domain

1. In the **Web** tab, find your default domain (e.g., `yourusername.pythonanywhere.com`)
2. **This is the domain you must enter in Google Play/App Store developer website**
3. Reload your web app by clicking the green **Reload** button

### Step 9: Verify Everything Works

1. Visit `https://yourusername.pythonanywhere.com`
2. Visit `https://yourusername.pythonanywhere.com/app-ads.txt`
3. Verify the content shows: `google.com, pub-7766892205717735, DIRECT, f08c47fec0942fa0`

### Step 10: Update AdMob

1. Go to your AdMob account
2. Enter your PythonAnywhere domain exactly: `yourusername.pythonanywhere.com`
3. Click **Check for updates**
4. Wait for Google to crawl (can take a few minutes to a few hours)

## 🔧 Troubleshooting

### App-ads.txt not found (404)
- Make sure the domain in AdMob matches exactly: `yourusername.pythonanywhere.com`
- Check that your web app is reloaded
- Visit the URL directly to confirm it's accessible

### Wrong content showing
- Clear your browser cache
- Check the URL is exactly `/app-ads.txt` (no trailing slash)

### PythonAnywhere errors
- Check the **Log files** in the Web tab for error details
- Verify the WSGI file has correct username
- Ensure virtual environment is activated when running commands

### Still having issues?
- Check PythonAnywhere's [Django tutorial](https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/)
- Review your error logs in the Web tab
- Make sure all file paths use your actual username

## 📝 Project Structure

```
pixsenhancer_web/
├── manage.py                 # Django management script
├── requirements.txt          # Python dependencies
├── README.md                # This file
├── .gitignore               # Git ignore rules
└── pixsenhancer/            # Main Django project
    ├── __init__.py
    ├── settings.py          # Django settings
    ├── urls.py              # URL routing (app-ads.txt served here)
    └── wsgi.py              # WSGI configuration
```

## 🔒 Security Notes

- The default `SECRET_KEY` is insecure. Set `DJANGO_SECRET_KEY` environment variable in production
- Set `DJANGO_DEBUG=False` in production
- Update `ALLOWED_HOSTS` in `settings.py` with your actual domain
- PythonAnywhere provides HTTPS by default

## 📚 Additional Resources

- [PythonAnywhere Django Guide](https://help.pythonanywhere.com/pages/DeployExistingDjangoProject/)
- [AdMob App-ads.txt Help](https://support.google.com/admob/answer/9363762)
- [IAB App-ads.txt Spec](https://iabtechlab.com/ads-txt/)

## 💡 Tips

- Your app-ads.txt will be cached for 1 hour (improves performance)
- Google typically crawls app-ads.txt within a few hours, but can take up to 24 hours
- Make sure the domain in your app store listing matches your PythonAnywhere domain exactly
- You can use a custom domain on PythonAnywhere (requires paid plan)

## ✅ Verification Checklist

Before submitting to AdMob:
- [ ] Django app is running on PythonAnywhere
- [ ] Can access homepage at your domain
- [ ] Can access `/app-ads.txt` and see correct content
- [ ] Domain matches Google Play/App Store developer website exactly
- [ ] Content shows: `google.com, pub-7766892205717735, DIRECT, f08c47fec0942fa0`
- [ ] Clicked "Check for updates" in AdMob

---

**Need help?** Check the troubleshooting section above or PythonAnywhere's help forum.

