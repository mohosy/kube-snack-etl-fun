#!/usr/bin/env bash
set -euo pipefail

kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/cronjob.yaml

echo "Applied namespace + cronjob manifests"
