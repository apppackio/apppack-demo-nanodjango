import os

import dj_database_url
from django.db import models
from django.http import HttpResponse
from nanodjango import Django

# DATABASE_URL is set by the AppPack database add-on; use SQLite when it's unset.
app = Django(
    SECRET_KEY=os.environ.get("SECRET_KEY", "insecure-dev-key-change-me"),
    DEBUG=os.environ.get("DEBUG", "").lower() in ("1", "true"),
    ALLOWED_HOSTS=["*"],  # AppPack's load balancer sits in front of the app
    DATABASES={
        "default": dj_database_url.config(
            default="sqlite:///db.sqlite3", conn_max_age=600
        )
    },
    CSRF_TRUSTED_ORIGINS=[
        o for o in os.environ.get("CSRF_TRUSTED_ORIGINS", "").split(",") if o
    ],
)


class Visit(models.Model):
    created = models.DateTimeField(auto_now_add=True)


@app.route("/")
def index(request):
    Visit.objects.create()
    return f"<h1>Hello from nanodjango on AppPack!</h1><p>Visits: {Visit.objects.count()}</p>"


@app.route("/healthz")
def healthz(request):
    # No database access, so the health check stays up if the DB is down.
    return HttpResponse("ok", content_type="text/plain")
