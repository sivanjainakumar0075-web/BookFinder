# BookFinder Lab 4 - Blue-Green Deployment

## 1. Overview

BookFinder uses a Blue-Green deployment strategy.
Two application containers run simultaneously:
- Blue: Version 1.0.0-blue (APP_RELEASE=blue)
- Green: Version 1.0.1-green (APP_RELEASE=green)

Nginx acts as a reverse proxy and directs incoming traffic
to the selected application version.

## 2. Container Configuration

| Component | Container | Host Port |
|---|---|---|
| Blue | tst_sivan_jainakumar_blue | 5002 |
| Green | tst_sivan_jainakumar_green | 5003 |
| Nginx Proxy | bookfinder-bluegreen-proxy | 5004 |

Both application containers use port 5000 internally.

## 3. Release Identification

The application supports configurable release identifiers.

- APP_VERSION identifies the application version.
- APP_RELEASE identifies the deployment slot.

Blue configuration:
- APP_VERSION=1.0.0-blue
- APP_RELEASE=blue

Green configuration:
- APP_VERSION=1.0.1-green
- APP_RELEASE=green

The home endpoint returns both the version and release.
The version endpoint returns the active application version.

## 4. Health Checks

The application provides a health endpoint:

GET /health

A successful response is:

{"status":"ok"}

The version endpoint identifies the active release:

GET /version

## 5. Traffic Switching

To deploy Green, update deployment/nginx/default.conf:

server host.docker.internal:5003;

Test the configuration:

docker exec bookfinder-bluegreen-proxy nginx -t

Reload Nginx:

docker exec bookfinder-bluegreen-proxy nginx -s reload

Verify the active version:

curl http://127.0.0.1:5004/version

Expected Green version:

1.0.1-green

## 6. Rollback Procedure

To return traffic to Blue, change the upstream server to:

server host.docker.internal:5002;

Test the configuration:

docker exec bookfinder-bluegreen-proxy nginx -t

Reload Nginx:

docker exec bookfinder-bluegreen-proxy nginx -s reload

Verify rollback:

curl http://127.0.0.1:5004/version

Expected Blue version:

1.0.0-blue

## 7. Test Results

- Blue and Green containers ran simultaneously.
- Both application health endpoints returned HTTP 200.
- Traffic switching from Blue to Green succeeded.
- Green health verification succeeded.
- Rollback from Green to Blue succeeded.

## 8. Deployment Environment

This implementation demonstrates Blue-Green deployment locally
using Docker containers and an Nginx reverse proxy.

Deployment to the shared course VM requires the instructor's
assigned GitHub self-hosted runner labels and host port.
