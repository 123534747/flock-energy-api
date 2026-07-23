# Authentication Protocol

1. Client requests the login page.
2. Client submits credentials using form-urlencoded POST.
3. Server returns a Better Auth session cookie.
4. Session cookie is reused for all subsequent requests.
5. Session automatically refreshes after TTL expiry.

Authentication uses cookie-based sessions instead of bearer tokens.
