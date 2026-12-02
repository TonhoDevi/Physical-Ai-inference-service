# Security and data handling

- Do not commit credentials, private data, environment files, or course
  material that is not licensed for redistribution.
- Use only public datasets with documented licenses.
- Keep model-service endpoints on a local or isolated network during study.
- Validate payload size, image format, and dimensions before decoding for
  inference.
- Reject arbitrary file paths and URLs supplied by clients.
- Bound timeouts, concurrency, and request retry behavior.
- Do not expose stack traces, absolute paths, or secrets in API errors.
- Use standard container users and do not bake secrets into images.
- Treat uploaded model artifacts and checkpoints as untrusted unless their
  provenance is verified.
