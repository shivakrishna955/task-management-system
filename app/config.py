import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    SECRET_KEY = os.getenv("4bf1aea8492cd36e53fa7b88ed3d609938377f171a72ce601ed4025a8d85e27e")

    SQLALCHEMY_DATABASE_URI = os.getenv("postgresql://taskmanagement_l15s_user:cWTpe46bV0wCOlNOnurMeB312hvPwmaf@dpg-dcqbmnajnfac73evud7g-a/taskmanagement_l15s")

    SQLALCHEMY_TRACK_MODIFICATIONS = False