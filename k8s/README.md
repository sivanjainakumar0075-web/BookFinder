# BookFinder Kubernetes Deployment — Lab 5

## Overview

BookFinder is deployed locally to a Kubernetes cluster created with Kind.

## Environment

- Platform: Ubuntu WSL2
- Container runtime: Docker
- Kubernetes distribution: Kind
- Cluster: gh-tst-sivan-jainakumar
- Namespace: gh-tst-sivan-jainakumar
- Application image: gh-tst-sivan-jainakumar-bookfinder:1.0.0

## Architecture and traffic flow

Traffic follows this path:

Ubuntu host (127.0.0.1:40651)
  -> Kind control-plane host port mapping
  -> Kubernetes NodePort (30051)
  -> BookFinder Service (port 5000)
  -> Ready BookFinder Pod (container port 5000)

## Health checks

The Deployment uses:

- Readiness probe: GET /health
- Liveness probe: GET /health

The Pod becomes ready when the health endpoint responds successfully.

## Verification

Home endpoint:

curl -i http://127.0.0.1:40651/

Health endpoint:

curl -i http://127.0.0.1:40651/health

Both endpoints returned HTTP 200 OK during local verification.

## Cleanup

After local assessment and evidence collection:

kind delete cluster --name gh-tst-sivan-jainakumar

This removes the local Kind cluster and releases its mapped host port.

## Assessment limitation

Port 40651 is for local practice only. The final shared GitHub runner deployment requires the instructor-assigned host port and runner labels.
