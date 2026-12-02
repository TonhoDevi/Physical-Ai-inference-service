# Architecture

## Target flow

```text
Image
  -> Spring client
  -> FastAPI inference endpoint
  -> preprocessing
  -> PyTorch model
  -> class + confidence + model version
```

## Responsibilities

### model-service

- Train and evaluate the classifier.
- Own preprocessing and the model artifact.
- Validate images before decoding or inference.
- Return predictable response and error schemas.
- Expose process health separately from model readiness.

### spring-client

- Forward supported image uploads.
- Apply connection and response timeouts.
- Preserve a client-visible error contract without leaking internals.
- Measure end-to-end latency after service warm-up.

## Integration rules

- The training and serving paths must use identical preprocessing.
- The model version is part of every successful inference response.
- The server receives image bytes, never a file path or arbitrary URL.
- Limits for payload size, image dimensions, and allowed formats are enforced
  before model execution.
- A classifier must load successfully before the service reports ready.

## Open decisions

- Select the public dataset and target classes.
- Select the initial model and baseline.
- Define the frozen request and response schemas.
- Define the final artifact metadata format.
