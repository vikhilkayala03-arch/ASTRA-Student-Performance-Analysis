# Setup and deployment

## Verified local workflow

Use Python 3.12 and the README commands. The database is bundled, so serving the app does not require preprocessing or a source download. First-time dependency installation needs internet access. The browser uses only local assets.

Check http://127.0.0.1:8000/health. Expected JSON: `{"status":"ok","records":1044}`. Then open `/`, change the subject filter, scroll through all six charts, inspect the SQL results and download a CSV. A local loopback address is accessible only on your own computer and is not a submission deployment URL.

## Render web service

This project includes a Render blueprint, `render.yaml`. The following instructions follow Render's [Flask deployment guide](https://render.com/docs/deploy-flask), checked 18 December 2026. Render's example uses Gunicorn. This project uses the cross-platform Waitress server via `python app.py`, binds to `HOST=0.0.0.0`, and reads Render's `PORT` environment variable.

1. Create a Git repository containing the **contents** of `Student_Performance_FDE`, so `app.py` and `requirements.txt` are at the repository root. Include the bundled database and source data. Exclude `.venv`, caches and local secrets.
2. Sign in to Render and connect that repository. Create a Web Service or use the supplied blueprint. If you choose a Web Service manually, set runtime Python, Python version 3.12.10, build command `pip install -r requirements.txt`, and start command `python app.py`.
3. Add environment variable `HOST=0.0.0.0` and optionally `MPLCONFIGDIR=/tmp/matplotlib`. Let Render provide `PORT`.
4. Use `/health` as the health-check path. Wait for the build and deployment to finish.
5. Open the actual `https://...onrender.com` URL shown by your service. Confirm `/health` returns 1,044 records. Verify filtering, all six charts, SQL tables, empty states and CSV export. Submit that exact service URL after these checks.

If the repo contains an extra enclosing folder, configure Render's Root Directory accordingly. Resource limits, sleeping behavior, prices and account requirements depend on your chosen hosting plan. No price or uptime promise is included. The bundled database is read-only at runtime, so no persistent writable disk is required for this demonstration. Future data editing would require a separate persistence design.

**Deployment status:** Configuration and instructions are included. No hosting account was used, no repository was published, and no public URL has been deployed or verified.

## Docker alternative

From the project root, with Docker installed:

```bash
docker build -t astra-student .
docker run --rm -p 8000:8000 astra-student
```

Then visit http://127.0.0.1:8000. The Dockerfile uses Python 3.12, installs the pinned requirements, includes the prebuilt database and starts Waitress. **Docker build/runtime were not tested in the authoring environment.**

## Troubleshooting

- `No module named waitress`: install `requirements.txt` with the same Python interpreter that starts the app.
- Port 8000 already in use: set `$env:PORT='8001'` in PowerShell or `PORT=8001 python app.py` on Linux/macOS, then open the matching local port.
- Database missing: stop the server and run `python preprocess.py` from the project folder with the project environment. Restart afterward.
- Slow first chart: the server renders PNGs and initializes fonts. Later requests use a bounded cache. Small hosting instances may take longer.
- Cannot access from another device: default `HOST=127.0.0.1` is local only. Public hosting uses `HOST=0.0.0.0` behind the provider's HTTPS service. Use the assigned public hostname in your browser.
- Python version mismatch: use Python 3.12 and reinstall into a fresh virtual environment. Do not edit dependency pins without rerunning tests.

Waitress reference: https://flask.palletsprojects.com/en/stable/deploying/waitress/.
