import os
from app import create_app

# Zappa looks for "app" by default via app_function in zappa_settings.json
app = create_app(os.getenv("ENV", "production"))

if __name__ == "__main__":
    # For local dev only (not used in Lambda)
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", "5000")))
