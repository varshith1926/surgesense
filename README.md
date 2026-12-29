# SurgeSense

## Configure the external APIs

Install the backend dependencies with `python -m pip install -r Backend/requirements.txt` in your virtual environment.
Copy `.env.example` to `.env` at the repository root. Fill in newly issued
`OPENWEATHER_API_KEY` and `SERPAPI_API_KEY` values there, then restart the backend.
The route lookup in `testing.py` only needs SerpApi.

On a hosted server, set the same names in the hosting platform's secret settings.
Environment variables take precedence over the local file. Keep credentials out of the
frontend, notebooks, request logs, and Git. Leave the example values blank.
