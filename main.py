import time

from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqladmin import Admin

from fastapi import FastAPI


time.tzset()

app = FastAPI()
