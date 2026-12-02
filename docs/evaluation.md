# Evaluation protocol

## Correctness

Record the dataset, license, split strategy, class distribution, seed, model,
hardware, framework versions, and exact commands.

Choose one primary metric:

- Accuracy for a balanced classification task.
- Macro-F1 for a materially imbalanced task.

Never select hyperparameters using the reserved test set. Compare every final
model with a fixed simple baseline.

## Inference checks

Cover:

- Valid supported images.
- Unsupported content type.
- Malformed or truncated image bytes.
- Oversized payloads.
- Dimensions above the configured limit.
- Missing or incompatible model artifact.
- Model-service timeout and unavailability.

## Load and latency

After warm-up, report:

- p50 and p95 end-to-end latency.
- Number of requests and concurrency.
- Error and timeout rates.
- Input dimensions and file size.
- CPU/GPU, RAM, operating system, and runtime versions.
- Client, preprocessing, and model-only timing where useful.

Model-only latency must not be presented as total user-observed latency.

## Publication

Publish both aggregate results and known failure categories. Do not hide failed
requests or report only the best run.
