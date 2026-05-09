````markdown
# HTTPS Hardening Lab Project

This project is a comprehensive lab environment designed to demonstrate and implement advanced HTTPS hardening techniques. It utilizes a containerized architecture with a FastAPI backend and an Nginx reverse proxy to enforce secure web communication, including HTTP-to-HTTPS redirection, HTTP Strict Transport Security (HSTS), and secure session cookies.

---

# Project Structure

```text
.
├── docker-compose.yml                 # Docker Compose configuration file
├── app/                               # Backend FastAPI application
│   ├── main.py                        # Application logic and routing
│   ├── Dockerfile                     # Docker image definition for the backend
│   ├── requirements.txt               # Python dependencies
│   └── templates/                     # HTML templates (Jinja2)
├── nginx/                             # Nginx reverse proxy configuration
│   ├── conf.d/                        # Nginx server block configurations
│   │   └── default.conf               # Main reverse proxy and security config
│   └── certs/                         # Directory for SSL/TLS certificates
└── testing/                           # Testing guides and verification scripts
    ├── evidence.sh                    # Script to test and gather security evidence
    ├── mitm_test_guide.md             # Guide for testing MITM SSL Stripping
    └── mitm_test_guide_vn.md          # Vietnamese guide for testing MITM SSL Stripping
````

---

# Configuration Files Explained

## `docker-compose.yml`

### What it is

The orchestrator configuration file for Docker Compose.

### What it stands for

It defines the multi-container application stack, including two main services:

* `web` (Nginx)
* `app` (FastAPI)

### How it is configured

* Binds ports `80` and `443` on the host machine to the Nginx container.
* Mounts the local `nginx/conf.d` and `nginx/certs` directories into the container.
* Links the backend FastAPI service so Nginx can proxy requests to it.

---

## `nginx/conf.d/default.conf`

### What it is

The main Nginx server block configuration.

### What it stands for

Acts as the gateway and reverse proxy for the application.

### How it is configured

#### HTTP to HTTPS Redirection

Listens on port `80` and redirects all traffic to HTTPS using:

```nginx
return 301 https://$host$request_uri;
```

#### SSL Configuration

Listens on port `443` with SSL enabled and loads certificates from:

```text
/etc/nginx/certs/
```

#### HSTS Enforcement

Adds the `Strict-Transport-Security` header to HTTPS responses so browsers will only communicate over HTTPS in future connections.

#### Reverse Proxy

Forwards requests to the internal FastAPI backend:

```text
http://app:8000
```

while preserving important headers such as:

* `X-Forwarded-Proto`

---

## `app/main.py`

### What it is

The core Python script for the FastAPI backend.

### What it stands for

Contains:

* Routing logic
* Template rendering
* Simulated authentication flow

### How it is configured

Defines endpoints for:

* `/` → Homepage rendering
* `/login` → Login form handling

Upon successful login, the application sets a secure session cookie with:

```python
httponly=True
secure=True
samesite='lax'
```

### Security Benefits

* `httponly=True`

  * Prevents JavaScript access to cookies (mitigates XSS)

* `secure=True`

  * Ensures cookies are only transmitted over HTTPS

* `samesite='lax'`

  * Helps mitigate CSRF attacks

---

## `app/Dockerfile`

### What it is

The build recipe for the backend Docker image.

### What it stands for

Provides an isolated and reproducible runtime environment for the FastAPI application.

### How it is configured

* Uses a lightweight Python `3.9` base image
* Installs dependencies from `requirements.txt`
* Copies application source code
* Starts the Uvicorn ASGI server on port `8000`

---

## `testing/mitm_test_guide.md` & `mitm_test_guide_vn.md`

### What they are

Step-by-step testing documentation.

### What they stand for

Demonstrate how to simulate a Man-in-the-Middle (MITM) SSL Stripping attack using `mitmproxy`.

### How they are used

The guides explain how to:

1. Configure a proxy server
2. Route browser traffic through the proxy
3. Attempt SSL stripping attacks
4. Verify that HSTS prevents protocol downgrade attacks

---

# How to Run the Project

## 1. Generate SSL Certificates

Before starting the project, place your SSL certificate and private key inside:

```text
nginx/certs/
```

For local testing, generate a self-signed certificate:

```bash
mkdir -p nginx/certs

openssl req -x509 -nodes -days 365 \
-newkey rsa:2048 \
-keyout nginx/certs/server.key \
-out nginx/certs/server.crt \
-subj "/C=US/ST=State/L=City/O=Organization/CN=localhost"
```

---

## 2. Build and Start the Containers

Use Docker Compose to build and launch the services:

```bash
docker-compose up --build -d
```

---

## 3. Verify Security Headers

### Check HTTP → HTTPS Redirection

```bash
curl -I http://localhost
```

### Check HSTS Header

Use `-k` because the certificate is self-signed:

```bash
curl -I -k https://localhost
```

```
```
