# 🚀 PythonAnywhere Deployment Checklist

Use this checklist to ensure your deployment goes smoothly.

## ✅ Pre-Deployment

- [ ] Code is ready and tested locally (`python manage.py runserver`)
- [ ] Verified `/app-ads.txt` works locally
- [ ] PythonAnywhere account created
- [ ] Code uploaded or cloned to PythonAnywhere

## ✅ Setup Steps

- [ ] Virtual environment created: `python3.10 -m venv venv`
- [ ] Dependencies installed: `pip install -r requirements.txt`
- [ ] Web app created (Manual configuration, Python 3.10)
- [ ] WSGI file configured with correct username
- [ ] Static files URL configured: `/static/` → `/home/USERNAME/pixsenhancer_web/staticfiles/`
- [ ] Static files collected: `python manage.py collectstatic --noinput`
- [ ] Database migrated: `python manage.py migrate`
- [ ] Environment variables set (optional but recommended):
  - [ ] `DJANGO_SECRET_KEY`
  - [ ] `DJANGO_DEBUG` = `False`

## ✅ Testing

- [ ] Web app reloaded
- [ ] Homepage accessible: `https://yourusername.pythonanywhere.com`
- [ ] app-ads.txt accessible: `https://yourusername.pythonanywhere.com/app-ads.txt`
- [ ] app-ads.txt shows: `google.com, pub-7766892205717735, DIRECT, f08c47fec0942fa0`
- [ ] No errors in error log (check Web tab → Log files)

## ✅ AdMob Configuration

- [ ] Domain entered in Google Play/App Store matches PythonAnywhere domain exactly
- [ ] Domain entered in AdMob matches PythonAnywhere domain exactly
- [ ] Clicked "Check for updates" in AdMob
- [ ] Waiting for Google to crawl (can take a few hours)

## 🔧 Quick Commands Reference

```bash
# Activate virtual environment
cd ~/pixsenhancer_web
source venv/bin/activate

# Collect static files
python manage.py collectstatic --noinput

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser
```

## 📝 Important URLs

- Your site: `https://yourusername.pythonanywhere.com`
- app-ads.txt: `https://yourusername.pythonanywhere.com/app-ads.txt`
- Admin (optional): `https://yourusername.pythonanywhere.com/admin/`

## 🆘 Having Issues?

1. Check error logs in PythonAnywhere Web tab
2. Review WSGI file for correct username
3. Verify virtual environment is activated
4. Ensure all paths use your actual username
5. Check README.md troubleshooting section

