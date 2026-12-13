# LLMOps Assignment 3: Deploying and Operating an LLM Service

This assignment builds on PromptOps and ModelOps by turning a lightweight Hugging Face model into a small, testable inference service.

## Objective

You will practice the operational lifecycle:

```text
Model -> Inference Application -> API -> Testing -> Container -> Health/Metrics
```

The goal is an understandable local service, not a production-scale platform. The instructor-selected model is configured as `sshleifer/tiny-gpt2` in `src/config.py`.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
make install
```

## Test-Driven Workflow

The starter repository contains real tests and incomplete functions marked `# TODO: STUDENT IMPLEMENT`. Run the tests first; they should fail meaningfully before the TODOs are completed.

```bash
make test
```

For each failure, find the related TODO, ask GitHub Copilot for help, implement and review the change, and run the tests again. Model tests use fakes so ordinary unit tests do not download or execute the Hugging Face model.

## Commands

```bash
make install
make test
make lint
make check
make run
make build
```

Run `make check` and `make build` before submitting. The Docker image can be started with:

```bash
docker run -p 8000:8000 llmops-assignment-3
```

## Local API Checks

With `make run` running in another terminal:

```bash
curl http://localhost:8000/health
curl -X POST http://localhost:8000/predict \
  -H "Content-Type: application/json" \
  -d '{"text":"The database connection is failing."}'
curl http://localhost:8000/metrics
```

## Assignment Tasks

Complete the TODOs in configuration, model loading and inference, service validation, FastAPI endpoints, request handling, and metrics. Load the model once at application lifetime rather than once per request. Keep model logic in `src/model.py`, application behavior in `src/service.py`, and HTTP concerns in `src/api.py`.

## Operational Analysis

### 1. Why should the model be loaded once rather than for every request?

Loading a language model for every request introduces unnecessary latency, memory consumption, and computational overhead. The implemented service uses lazy loading and caches the model and tokenizer in memory. A thread lock prevents simultaneous requests from initializing multiple copies of the model. Subsequent requests reuse the initialized components, improving inference efficiency and reducing resource consumption.

### 2. Why is a health endpoint useful?

A health endpoint provides a lightweight mechanism for checking whether the API service is running and responding to requests. The `/health` endpoint returns a successful HTTP 200 response with an operational status. Health endpoints are useful for monitoring systems, container orchestration, availability checks, and automated recovery mechanisms. However, the implemented endpoint checks API liveness rather than model readiness.

### 3. What should happen when inference fails?

Inference failures should be handled gracefully without terminating the application. Invalid input should produce an HTTP 422 response, while unexpected inference failures should return an HTTP 500 response with a meaningful error message. The implemented service uses exception handling and a finally block to record request latency even when inference fails. Production systems should additionally record detailed internal error logs for troubleshooting.

### 4. Why should application logic be separated from the API layer?

Separating application logic from the API layer improves maintainability, modularity, reusability, and testability. The model layer handles Hugging Face model initialization and inference, the service layer performs input validation and response formatting, and the API layer manages HTTP requests, status codes, and operational metrics. This separation allows individual components to be tested independently using mocked dependencies without downloading or executing the actual language model.

### 5. What metrics would you monitor in a real production LLM service?

A production LLM service should monitor:

- Total request count and request throughput.
- Average inference latency and latency percentiles such as P50, P95, and P99.
- Failed requests and HTTP error rates.
- CPU, GPU, and memory utilization.
- Input and output token counts.
- Model loading time and cold-start latency.
- Concurrent requests and queue length.
- Service availability and uptime.
- Inference cost and response quality.

The implemented service currently tracks prediction request count and average latency through the `/metrics` endpoint.

### 6. What limitations does this simple service have?

The service uses the extremely small `sshleifer/tiny-gpt2` model, which has limited language understanding and generation capabilities. During testing, the model repeatedly generated the word "stairs" instead of a meaningful response.

The service also lacks authentication, rate limiting, persistent metrics, distributed monitoring, GPU acceleration, advanced request scheduling, and horizontal scaling. Metrics are stored in process memory and reset whenever the application restarts. Additionally, the first inference request includes model initialization overhead. Concurrent metric updates are not fully synchronized, making the current implementation more suitable for small-scale local experimentation than production deployment.

## Experimental Results

| Metric | Result |
|---|---|
| Model | sshleifer/tiny-gpt2 |
| API Framework | FastAPI |
| Python Version | 3.11.18 (local environment) |
| Maximum Input Length | 2,000 characters |
| Maximum New Tokens | 64 |
| Unit Tests | 11/11 passed |
| Ruff Linting | All checks passed |
| Initial Docker Build Time | 53.3 seconds |
| Initial Docker Image Disk Usage | 1.25 GB |
| Local First-Request Latency | 2.694323 seconds |
| Docker First-Request Latency | 5.788013 seconds |
| Health Endpoint | HTTP 200 |
| Prediction Endpoint | HTTP 200 |
| Metrics Endpoint | HTTP 200 |
| Local Invalid Input Handling | HTTP 422 |

The latency measurements represent the initial experiments and include model initialization overhead. They are not steady-state performance benchmarks.

## Conclusion

The assignment successfully demonstrated the operational lifecycle of a lightweight language model, including model initialization, cached inference, application-level validation, REST API deployment, automated testing, operational metrics, and Docker containerization.

All 11 unit tests and Ruff linting checks passed successfully. The inference service was successfully executed both locally and inside a Docker container. Although the model generated repetitive and semantically limited responses, the experiment demonstrated the engineering principles required to deploy and operate a small LLM inference service.

## Copilot Policy

GitHub Copilot may help with FastAPI, Pydantic, mocking, error handling, Docker, debugging, and Ruff. You remain responsible for understanding, reviewing, and testing the generated code.
