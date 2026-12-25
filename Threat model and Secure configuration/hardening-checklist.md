# Prioritized hardening checklist

- [ ] **1. R1 (High)**: Rate limit and generic errors; add MFA. Verify: Sixth attempt in a minute returns 429.
- [ ] **2. R2 (Medium)**: scrypt hashes; keep users.db out of Git; limit file access. Verify: No plaintext in DB; git status hides users.db.
- [ ] **3. R4 (Medium)**: Parameterized queries and input allowlist. Verify: Code review and malformed input test.
- [ ] **4. R8 (Medium)**: Pin versions and audit dependencies. Verify: pip-audit report reviewed.
- [ ] **5. R6 (Medium)**: Log time account IP and result without passwords. Verify: Failed and successful logins appear in log.
- [ ] **6. R7 (Medium)**: Rate limit and request size cap; proxy limits when deployed. Verify: Large and repeated requests are rejected.
- [ ] **7. R3 (Low)**: HttpOnly Secure SameSite; expiry; server-side logout; HTTPS when deployed. Verify: Old cookie fails after logout.
- [ ] **8. R5 (Low)**: CSRF token and SameSite=Strict. Verify: POST without token returns 400.
