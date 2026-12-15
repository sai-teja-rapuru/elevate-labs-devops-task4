#!/usr/bin/env bash
set -e
echo "Running DevOps service health check..."
python3 src/app.py
echo "Health check passed successfully!"
