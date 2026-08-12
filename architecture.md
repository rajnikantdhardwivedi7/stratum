# Architecture

```mermaid
flowchart TD
 A[Market Data]-->B[Validation]; B-->C[Feature Engineering]; C-->D[ML]; C-->E[Mathematics]; D-->F[Signals]; E-->F; F-->G[Portfolio/Backtest]; G-->H[Risk]; H-->I[FastAPI]; I-->J[React Dashboard]
```

Interfaces are kept in provider, feature, model, signal and backtest modules so business logic is not embedded in API/UI code.
