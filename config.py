import os

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-development-secret")
