from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
from fastapi import FastAPI, Request, Response

REQUEST_COUNT = Counter('capstone_requests_total', 'Total API requests', ['endpoint'])
REQUEST_LATENCY = Histogram('capstone_request_latency_seconds', 'Request latency seconds', ['endpoint'])

def setup_metrics(app: FastAPI):
    @app.middleware('http')
    async def metrics_middleware(request: Request, call_next):
        endpoint = request.url.path
        with REQUEST_LATENCY.labels(endpoint=endpoint).time():
            response = await call_next(request)
        REQUEST_COUNT.labels(endpoint=endpoint).inc()
        return response

    @app.get('/metrics')
    async def metrics():
        content = generate_latest()
        return Response(content=content, media_type=CONTENT_TYPE_LATEST)
