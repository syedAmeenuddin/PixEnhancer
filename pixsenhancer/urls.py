"""
URL configuration for pixsenhancer project.
"""
from django.contrib import admin
from django.urls import path
from django.http import HttpResponse
from django.views.decorators.cache import cache_control

@cache_control(max_age=3600)
def app_ads_txt(request):
    """Serve app-ads.txt file with correct content type."""
    content = "google.com, pub-7766892205717735, DIRECT, f08c47fec0942fa0"
    return HttpResponse(content, content_type='text/plain')

def home(request):
    """Simple home page."""
    html = """
    <!DOCTYPE html>
    <html>
    <head>
        <title>PixsEnhancer - AI Photo Editor</title>
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <style>
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
            }
            .container {
                background: white;
                padding: 40px;
                border-radius: 15px;
                box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            }
            h1 {
                color: #333;
                margin-bottom: 10px;
                font-size: 2.5em;
            }
            .subtitle {
                color: #666;
                margin-bottom: 30px;
                font-size: 1.2em;
            }
            .app-banner {
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                padding: 30px;
                border-radius: 10px;
                margin: 20px 0;
                text-align: center;
            }
            .app-banner h2 {
                margin-top: 0;
                font-size: 1.8em;
            }
            .app-banner p {
                font-size: 1.1em;
                margin: 15px 0;
            }
            .download-btn {
                display: inline-block;
                background: white;
                color: #667eea;
                padding: 15px 40px;
                border-radius: 8px;
                text-decoration: none;
                font-weight: bold;
                font-size: 1.1em;
                margin-top: 15px;
                transition: transform 0.2s, box-shadow 0.2s;
            }
            .download-btn:hover {
                transform: translateY(-2px);
                box-shadow: 0 5px 20px rgba(0,0,0,0.3);
                text-decoration: none;
            }
            .info {
                background: #f0f0f0;
                padding: 20px;
                border-radius: 8px;
                margin: 20px 0;
            }
            .info h3 {
                margin-top: 0;
                color: #333;
            }
            a {
                color: #667eea;
                text-decoration: none;
            }
            a:hover {
                text-decoration: underline;
            }
            code {
                background: #e0e0e0;
                padding: 2px 6px;
                border-radius: 3px;
                font-family: 'Courier New', monospace;
            }
            .features {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                gap: 15px;
                margin: 20px 0;
            }
            .feature {
                background: #f9f9f9;
                padding: 15px;
                border-radius: 8px;
                text-align: center;
            }
            .feature-icon {
                font-size: 2em;
                margin-bottom: 10px;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🎨 PixsEnhancer AI</h1>
            <p class="subtitle">Unlock the power of AI and edit your photos professionally with ease!</p>
            
            <div class="app-banner">
                <h2>📱 Download Our App</h2>
                <p>Transform your ordinary photos into stunning visuals using advanced AI-driven tools.</p>
                <a href="https://play.google.com/store/apps/details?id=com.pixsenhancer.app" 
                   target="_blank" 
                   class="download-btn">
                    Get it on Google Play
                </a>
            </div>
            
            <div class="features">
                <div class="feature">
                    <div class="feature-icon">✨</div>
                    <strong>AI Background Remover</strong>
                </div>
                <div class="feature">
                    <div class="feature-icon">🎯</div>
                    <strong>Photo Enhancer</strong>
                </div>
                <div class="feature">
                    <div class="feature-icon">🎨</div>
                    <strong>Smart Filters</strong>
                </div>
                <div class="feature">
                    <div class="feature-icon">⚡</div>
                    <strong>One-Tap Magic</strong>
                </div>
            </div>
            
            <div class="info">
                <h3>📋 App-ads.txt Status</h3>
                <p>✓ Your app-ads.txt file is properly configured and served at:</p>
                <p><strong><a href="/app-ads.txt" target="_blank">/app-ads.txt</a></strong></p>
                <p>Publisher ID: <code>pub-7766892205717735</code></p>
            </div>
        </div>
    </body>
    </html>
    """
    return HttpResponse(html)

urlpatterns = [
    path('admin/', admin.site.urls),
    path('app-ads.txt', app_ads_txt, name='app-ads-txt'),
    path('', home, name='home'),
]

