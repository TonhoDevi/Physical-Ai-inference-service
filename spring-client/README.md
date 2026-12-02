# Spring client

Spring Boot client and orchestrator for the P1 inference flow.

It will own HTTP timeouts, upload validation at the client boundary,
stable error propagation, and end-to-end timing. The service does not
receive or execute arbitrary server-side file paths.

Implementation is planned after the FastAPI request and response contracts are
frozen.

## Prerequisites

- Java 21
- Maven 3.9 or later

## Commands

```powershell
mvn test
mvn spring-boot:run
```

Build validation and application code will be added in the corresponding
increment.
