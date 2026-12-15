from functools import wraps
from time import perf_counter

from flask import Response, make_response
from prometheus_client import (
    CONTENT_TYPE_LATEST, CollectorRegistry, Counter, Gauge, Histogram, generate_latest,
)

registry = CollectorRegistry()
requests_total = Counter("chat_requests", "Completed chat requests", ["outcome"], registry=registry)
for outcome in ("success", "error"):
    requests_total.labels(outcome)
inprogress = Gauge("chat_inprogress_requests", "Active chat requests", registry=registry)
duration = Histogram(
    "chat_request_duration_seconds", "Server time for a chat request",
    buckets=(.05, .1, .2, .5, 1, 2, 3, 4, 5, 10, 30, 90), registry=registry,
)


def expose():
    return Response(generate_latest(registry), content_type=CONTENT_TYPE_LATEST)


def measure_chat(view):
    @wraps(view)
    def measured(*args, **kwargs):
        started = perf_counter()
        outcome = "error"
        with inprogress.track_inprogress():
            try:
                response = make_response(view(*args, **kwargs))
                if 200 <= response.status_code < 300:
                    outcome = "success"
                return response
            finally:
                duration.observe(perf_counter() - started)
                requests_total.labels(outcome).inc()

    return measured
