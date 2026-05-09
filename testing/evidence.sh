#!/bin/bash

echo "======================================"
echo " HTTPS Hardening Evidence Generation"
echo "======================================"

echo ""
echo "1. Testing HTTP to HTTPS Redirection (Port 80 -> Port 443)"
echo "----------------------------------------------------------"
curl -I http://localhost

echo ""
echo "2. Testing HTTPS Response for HSTS Header"
echo "----------------------------------------------------------"
curl -I -k https://localhost

echo ""
echo "3. Testing Secure & HttpOnly Cookie Flags"
echo "----------------------------------------------------------"
echo "Sending a fake login request to capture the Set-Cookie header..."
curl -i -k -X POST -F "username=test" -F "password=test" https://localhost/login | grep "Set-Cookie"

echo ""
echo "======================================"
echo " Evidence collection complete."
echo "======================================"
