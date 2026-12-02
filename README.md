# Physical AI P1 - Inference Service

An end-to-end image-classification project connecting a PyTorch model to a
FastAPI inference service and a Spring Boot client.

This repository is the first implementation project in a broader Physical AI
roadmap. It focuses on a reproducible inference path, explicit contracts,
measurable performance, and documented failure modes rather than production
scale.

## Scope

Included in the minimum viable project:

- A small image classifier trained with PyTorch.
- A FastAPI service with health and image-inference endpoints.
- A Spring Boot client with timeouts and controlled error propagation.
- Docker containers and a local Compose setup.
- Automated tests, evaluation metrics, latency measurements, and a public demo.

Explicitly excluded from the first version:

- Authentication and authorization.
- Kubernetes and distributed training.
- Arbitrary model selection from client input.
- Production infrastructure and monitoring.
- Direct file paths or remote URLs as server-side inputs.

## Repository layout

```text
.
├── model-service/     PyTorch training and FastAPI inference
├── spring-client/     Spring Boot orchestration/client
├── docs/              Architecture, decisions, and evaluation protocol
└── compose.yaml       Local multi-service execution
```

## Current status

The repository contains the initial project structure and environment
contracts. Model training, inference, integration, evaluation, and the final
demo are pending.

## Prerequisites

- Python 3.11
- Java 21
- Maven 3.9 or later
- Docker with Compose

GPU support is optional for the first iteration. A small CPU-only baseline must
remain executable.

## Environment contract

The services communicate over HTTP only. The intended baseline configuration is:

| Variable | Default | Used by |
| --- | --- | --- |
| `MODEL_SERVICE_PORT` | `8000` | model-service |
| `SPRING_CLIENT_PORT` | `8080` | spring-client |
| `MODEL_SERVICE_URL` | `http://localhost:8000` | spring-client |
| `MODEL_ARTIFACT_PATH` | `artifacts/model.pt` | model-service |
| `MODEL_VERSION` | `0.1.0` | model-service |

Copy `.env.example` to `.env` for local overrides. Never commit credentials,
private data, or local environment files.

## Development plan

1. Train and evaluate a small PyTorch baseline on a public, licensed dataset.
2. Freeze preprocessing and define the model artifact format.
3. Implement health and inference endpoints in FastAPI.
4. Add the Spring Boot client and end-to-end error handling.
5. Containerize both services and verify clean-start execution.
6. Measure correctness and p50/p95 end-to-end latency.
7. Record limitations, a post-implementation demo, and evidence links.

## Definition of done

- A clean environment can install, train, serve, and test the project.
- Baseline and final model results are comparable without data leakage.
- Invalid input, unavailable services, and timeouts are tested.
- The dataset and model provenance are documented.
- p50/p95 latency and error rate use a documented load protocol.
- The README, architecture, metrics, limitations, and demo are complete.

## References

Technical decisions and the evaluation protocol are documented in
[`docs`](docs/README.md).
