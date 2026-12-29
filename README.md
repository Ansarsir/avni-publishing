# Avni Publishing

Private backend scaffold for the Avni Instagram publishing workflow.

## Current endpoints
- `GET /` — service information
- `GET /health` — runtime and integration-credential status
- `POST /publish` — validates an Instagram publishing request; deliberately refuses to publish until the Metricool API adapter is configured and verified.

## Required Railway variables
- `METRICOOL_USER_TOKEN` — Metricool API credential (do not commit it)
- `DROPBOX_ACCESS_TOKEN` — optional, only if the service needs to retrieve media directly from Dropbox

## Important
This initial deployment is infrastructure only. It does not generate images or publish posts yet. The Metricool API publishing adapter and secure media handoff must be implemented and tested before automated posting is enabled. Never put access tokens in GitHub files.
