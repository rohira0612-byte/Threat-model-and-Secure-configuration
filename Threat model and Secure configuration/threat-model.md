# Threat model: small login web app

```mermaid
flowchart LR
  U([User or attacker])
  D([Developer])
  subgraph Laptop[Trust boundary: server machine]
    A[Flask app]
    DB[(users.db: password hashes, sessions)]
  end
  P[[External: PyPI packages]]
  U -- "TB1: username, password, cookie" --> A
  A -- session cookie --> U
  A <--> DB
  D -- code and config --> A
  P -- "TB2: Flask, Werkzeug" --> A
```

**Assets:** passwords, session tokens, accounts, application code, availability.

**Assumptions:** local lab on 127.0.0.1; a real deployment would add HTTPS and a reverse proxy. Scores are judgement calls, not measurements. Controls are recommendations until verified.
