web: gunicorn --access-logfile - --bind 0.0.0.0:$PORT --forwarded-allow-ips '*' app:app
release: nanodjango manage app.py migrate --noinput
