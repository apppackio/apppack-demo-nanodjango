# AppPack Demo App (nanodjango)

A small [nanodjango](https://nanodjango.dev) application for [AppPack](https://apppack.io). The whole app is in `app.py`: `/` records a visit in the database and shows the total, and `/healthz` returns `ok` without touching the database.

## Deploy on AppPack

Fork this repository, then create a database (once per cluster) and the app with the database add-on:

```shell
apppack create database
apppack create app nanodjango-demo --addon-database
```

Use `/healthz` as the healthcheck path when prompted. See the [AppPack docs](https://docs.apppack.io) for the full walkthrough ([deploy your first app](https://docs.apppack.io/tutorials/deploy-first-app/), [databases](https://docs.apppack.io/how-to/add-ons/using-databases/)).

The add-on sets `DATABASE_URL`, which the app reads with `dj-database-url`. The `release` line in the `Procfile` runs migrations before each deploy. Set `SECRET_KEY` as a config variable (`apppack -a nanodjango-demo config set SECRET_KEY=...`).

## Run locally

```shell
uv venv && uv pip install -r requirements.txt
.venv/bin/nanodjango manage app.py migrate
.venv/bin/gunicorn app:app
```

Without `DATABASE_URL` it uses a local SQLite file. Run the tests with `.venv/bin/python -m unittest tests.py`.

The migration in `migrations/` was generated with `nanodjango manage app.py makemigrations app`; regenerate it if you change the model.
