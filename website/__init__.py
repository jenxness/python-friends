from fastapi import FastAPI
import sentry_sdk

sentry_sdk.init(
    traces_sample_rate=1.0,
    profile_session_sample_rate=1.0,
    profile_lifecycle="trace",
)

app = FastAPI()

@app.get("/error")
async def trigger_error():
    division_by_zero = 1 / 0