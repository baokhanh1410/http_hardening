# PROJECT CONTEXT: HTTPS HARDENING AND MITM ATTACK RESISTANCE

## 1. Project Objective
The goal is to implement an HTTPS system with advanced security mechanisms and rigorously evaluate its resistance to Man-in-the-Middle (MITM) attacks according to established security standards.

## 2. Technology Stack & Tooling
To ensure a consistent and isolated lab environment, the project strictly uses the following stack:
* **Languages & Formats:** Python (FastAPI for backend logic), HTML (for the fake login UI), YAML (for orchestration), and Nginx Configuration syntax.
* **Infrastructure:** Docker and Docker Compose for containerizing the application and reverse proxy.
* **Web Server:** Nginx (running via Docker image) acting as the HTTPS reverse proxy.
* **Security Tools:** OpenSSL for generating self-signed certificates (`localhost.crt`, `localhost.key`) for local HTTPS testing.
* **Development & Testing:** IDE (VS Code, Antigravity) for workspace and terminal management, alongside Web Browser DevTools (Network/Application tabs) for extracting cookie and header evidence.

## 3. Technical Implementation Requirements
Based on the official grading criteria, the implementation must strictly follow these steps:

### Step 1: Setup HTTPS Server
* **Web Server:** Install and configure Nginx or Apache.
* **Certificate:** Configure HTTPS with a valid certificate. (Use OpenSSL to generate a robust certificate for the local lab).

### Step 2: Implement Security Features
The server configuration must explicitly include the following hardening mechanisms:
* **HSTS:** Enable HTTP Strict Transport Security.
* **Redirection:** Force redirect all HTTP traffic to HTTPS.
* **Secure Cookies:** Configure the application and server to issue secure cookies (flags: `Secure`, `HttpOnly`).
* **Certificate Validation:** Enable strict certificate validation mechanisms.

## 4. Attack Simulation & Security Testing Requirements
The implementation is only complete if it can be tested against active threats.

### Step 3: Attack Simulation
* **MITM & SSL Stripping:** Provide a method or script to simulate a MITM attack, specifically attempting SSL stripping against the configured server.

### Step 4: Security Testing
Provide a testing checklist and scripts to verify:
* Browser warnings when encountering fake/invalid certificates.
* Certificate validation processes.
* Strict HTTPS enforcement (verifying HSTS and redirects work under attack conditions).

## 5. Deliverables Requested from AI
Please generate the following technical assets to fulfill the project requirements using Docker, Python (for the backend application), and Nginx:

1. **System Infrastructure:** A `docker-compose.yml` to orchestrate the Nginx web server and a Python web application.
2. **Server Configuration:** The Nginx configuration file containing all Step 2 hardening features (HSTS, Redirects, Secure Cookie headers).
3. **Application Code:** A Python application that sets a session cookie, demonstrating how to apply `Secure` and `HttpOnly` flags at the application level.
4. **Attack Simulation Guide:** Step-by-step commands or a Python script (e.g., using `mitmproxy` or custom socket programming) to safely simulate an SSL stripping MITM attack within the Docker environment to satisfy Step 3.
5. **Evidence Generation Commands:** Bash commands (e.g., using `curl -I`) to quickly print out the HTTP response headers to prove the existence of HSTS, redirects, and secure cookies for the final report.