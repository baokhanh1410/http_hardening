# MITM SSL Stripping Testing Guide

This guide describes how to simulate a Man-in-the-Middle (MITM) SSL stripping attack against our local server and verify that our server hardening (HSTS) effectively prevents it.

## Prerequisites
- Install `mitmproxy` (e.g., `brew install mitmproxy` or `apt-get install mitmproxy`).
- Ensure the Docker Compose stack is running (`docker-compose up -d`).

## Step 1: Start `mitmproxy` in Transparent Mode (or as a Regular Proxy)

For a simple local test without complex IP routing, we can use `mitmproxy` in regular proxy mode or reverse proxy mode. Since we are testing our server's behavior, let's use reverse proxy mode targeting our local web server:

```bash
# Listen on port 8080 and proxy traffic to our application's port 80
mitmproxy --mode reverse:http://localhost:80 -p 8080
```

Wait, SSL stripping typically attempts to intercept HTTP links and prevent the redirect to HTTPS.

### Using `sslstrip` or `mitmproxy` scripts

`mitmproxy` can use scripts to perform SSL stripping (rewriting `https://` links to `http://` in responses, and hijacking the subsequent HTTP requests). 

To simulate the attacker's perspective:
1. Start `mitmproxy` on port 8080.
2. Configure your browser to use `127.0.0.1:8080` as an HTTP/HTTPS proxy.
3. Access `http://localhost`.

## Step 2: The Attack & Server Defense

Normally, if an attacker strips the SSL, the victim remains on HTTP.

**What happens with our setup?**
1. The user navigates to `http://localhost`.
2. The proxy forwards this to our Nginx server.
3. Nginx responds with a `301 Moved Permanently` to `https://localhost`.
4. The proxy forwards this redirect to the user.
5. The user's browser attempts to connect to `https://localhost`.
6. Our Nginx server serves the HTTPS connection and includes the `Strict-Transport-Security` (HSTS) header.
7. The browser securely connects and caches the HSTS policy for `localhost`.

## Step 3: Verifying HSTS Enforcement (Resistance)

Once the HSTS header is received, the browser will *refuse* to connect over HTTP.

1. In Chrome, go to `chrome://net-internals/#hsts`.
2. Under "Query HSTS/PKP domain", enter `localhost` and click Query. You should see it is known to the browser.
3. Try to navigate to `http://localhost` again.
4. If a MITM attacker tries to intercept this new request, they will fail because the browser *internally* upgrades the request to `https://localhost` before it even leaves the computer. The attacker never sees the HTTP request!
5. If the attacker presents a fake SSL certificate for `https://localhost`, the browser will present an unbypassable warning (or if using a custom CA, it might bypass, but HSTS ensures the connection is strictly HTTPS).

## Conclusion

The server effectively resists SSL stripping by:
1. Enforcing HTTP to HTTPS redirection.
2. Providing the `Strict-Transport-Security` header, ensuring the browser will only ever use HTTPS for subsequent connections, neutralizing any future SSL stripping attempts.
