# Risk register

Score = likelihood (1-5) x impact (1-5). High >= 12, Medium 9-11, Low < 9.

| Rank | ID | STRIDE | Abuse case | L | I | Score | Level |
|---|---|---|---|---|---|---|---|
| 1 | R1 | Spoofing | Attacker guesses or reuses passwords at /login | 4 | 4 | 16 | High |
| 2 | R2 | Information disclosure | users.db is copied from the laptop or repository | 2 | 5 | 10 | Medium |
| 3 | R4 | Tampering | SQL injection through form fields | 2 | 5 | 10 | Medium |
| 4 | R8 | Elevation of privilege | Vulnerable dependency allows code execution | 2 | 5 | 10 | Medium |
| 5 | R6 | Repudiation | User denies a login and there is no record | 3 | 3 | 9 | Medium |
| 6 | R7 | Denial of service | Request flood exhausts password hashing | 3 | 3 | 9 | Medium |
| 7 | R3 | Spoofing | Stolen session cookie is replayed | 2 | 4 | 8 | Low |
| 8 | R5 | Tampering | Another site submits a forged POST | 2 | 3 | 6 | Low |
