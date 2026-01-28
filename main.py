import sys
import logging
from fastapi import FastAPI, Request

# Configure logging to stdout
logging.basicConfig(
    stream=sys.stdout,
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
logger = logging.getLogger("app")

app = FastAPI()


@app.get("/headers")
async def headers(request: Request):
    """Log all request headers to stdout via logging and return a small JSON response."""
    hdrs = dict(request.headers)
    logger.info("Received request with %d headers", len(hdrs))
    for k, v in hdrs.items():
        logger.info("Header - %s: %s", k, v)
    return {"logged": True, "count": len(hdrs)}
