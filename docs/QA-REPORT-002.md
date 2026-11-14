# QA-REPORT TASK-005 — Phase 1 rerun

Hasil: **PASS**

Branch: `test/TASK-005-phase1-rerun`
Assembled integration HEAD: `851a7549cf3a35e07d0285c6b80741b0c6cb4f51`
Date: `2026-11-14`
Scope: Updated phase 1 baseline from TASK-002, TASK-003, and TASK-004. QA only; no application or configuration code was changed.

## Checklist acceptance criteria

- [x] Server install/check command works from `/server`.
  - Runtime: `node v25.2.1`, `npm 11.6.2`.
  - Command: `cd server && npm ci`
  - Result: `added 82 packages, and audited 83 packages in 1s`; `found 0 vulnerabilities`.
  - Command: `cd server && npm run check`
  - Result: exit `0`; all configured `node --check` commands completed.
  - Evidence: `docs/qa-evidence/server-commands.txt`.

- [x] `GET /api/health` returns the contracted response and unknown routes return the standard error shape.
  - Real server command: `cd server && npm start`
  - Server output: `Server listening on port 3000`.
  - Request: `curl -sS -i http://127.0.0.1:3000/api/health`
  - Response: HTTP `200`; `{"success":true,"data":{"service":"server","status":"ok"}}`.
  - Request: `curl -sS -i http://127.0.0.1:3000/api/unknown`
  - Response: HTTP `404`; `{"success":false,"message":"Route not found","errors":[]}`.
  - Request: `curl -sS -i -X POST http://127.0.0.1:3000/api/health -H 'content-type: application/json' --data-binary '{"broken":'`
  - Response: HTTP `400`; `{"success":false,"message":"Invalid JSON body","errors":[]}`.
  - No response contained a stack trace.
  - Command: `cd server && npm test`
  - Result: `3` tests, `3` pass, `0` fail.
  - Evidence: `docs/qa-evidence/server-http.txt`, `docs/qa-evidence/server-commands.txt`.

- [x] Client install/build command works from `/client`.
  - Runtime: `node v25.2.1`, `npm 11.6.2`.
  - Command: `cd client && npm ci`
  - Result: `added 102 packages, and audited 103 packages in 3s`; `found 0 vulnerabilities`.
  - Command: `cd client && npm run check`
  - Result: exit `0`.
  - Command: `cd client && npm test`
  - Result: `1` test, `1` pass, `0` fail.
  - Command: `cd client && npm run build`
  - Result: exit `0`; Next.js `16.4.6` compiled successfully and prerendered `/` and `/_not-found`.
  - Command: `cd client && npm audit --omit=dev`
  - Result: exit `0`; `found 0 vulnerabilities`.
  - Evidence: `docs/qa-evidence/client-commands.txt`.

- [x] Root client route renders at desktop and mobile widths without a console error that blocks use.
  - Built-client smoke URL: `http://127.0.0.1:3000/` using `npm start`.
  - Desktop `1440x900`: title `OrderTrack | Operations workspace`; `errors: []`; `scrollWidth: 1425`; first Tab focused `Skip to main content`; computed focus outline `solid`, `3px`.
  - Mobile `390x844`: `scrollWidth: 390`, viewport width `390`; `errors: []`; `mainVisible: true`; no horizontal overflow.
  - Semantic landmarks present: application navigation aside, primary nav, header, main, system aside, and footer.
  - Visual inspection found no clipping, overlap, unreadable text, or responsive overflow in the desktop/mobile shell.
  - Evidence: `docs/qa-evidence/client-desktop-shell.png`, `docs/qa-evidence/client-mobile-shell.png`.

- [x] Environment templates contain names only and the repository has no committed secret.
  - Templates checked: `client/.env.example`, `server/.env.example`.
  - Secret/config assignments are blank. The only nonblank template assignment is documented non-secret local `PORT=3000`.
  - Local `client/.env` and `server/.env` are ignored by `.gitignore`.
  - Precise scan: `tracked_files=49`, `text_files_scanned=41`, `excluded_lockfiles=2`, `binary_files_skipped=6`, `dependency_url_lines_skipped=0`, `secret_matches=0`.
  - The scan excluded dependency lockfiles and dependency URL lines as required; no private-key, cloud-key, token, or JWT-shaped match was found.
  - Evidence: `docs/qa-evidence/config-env-checks.txt`, `docs/qa-evidence/secret-scan.txt`.

- [x] `git diff --check` passes on the assembled result.
  - Result: exit `0`, no output.

## Requested follow-up checks

### Next config and rewrite

- Exactly one tracked Next config exists: `client/next.config.mjs`.
- No `client/next.config.js` exists.
- Rewrite probe with `API_SERVER_URL=https://server.example.test` returned:

```json
[
  {
    "source": "/api/:path*",
    "destination": "https://server.example.test/api/:path*"
  }
]
```

- `docs/ENV.md` identifies `client/next.config.mjs` and documents the same server-side rewrite behavior.
- Evidence: `docs/qa-evidence/next-config-rewrite.txt`.

### Env template comment

- `client/.env.example` line 3 now reads: `# API_SERVER_URL is read by next.config.mjs for the server-side rewrite only.`
- This matches the single tracked config and `docs/ENV.md`.

## Findings

No findings. All TASK-005 phase 1 acceptance criteria and requested rerun checks passed.

## Checks not in acceptance criteria

- Server automated tests: PASS (`3/3`).
- Client static check: PASS.
- Client automated test: PASS (`1/1`).
- Client production build: PASS.
- Client production dependency audit excluding dev dependencies: PASS (`0` vulnerabilities).
- Real health, unknown-route, and malformed-JSON requests: PASS.
- Desktop/mobile shell smoke and visual inspection: PASS.
- No production deployment was performed.
- No application or configuration code was fixed or modified by QA.

## Files changed by QA

- `docs/QA-REPORT-002.md`
- `docs/qa-evidence/client-commands.txt`
- `docs/qa-evidence/client-desktop-shell.png`
- `docs/qa-evidence/client-mobile-shell.png`
- `docs/qa-evidence/config-env-checks.txt`
- `docs/qa-evidence/next-config-rewrite.txt`
- `docs/qa-evidence/secret-scan.txt`
- `docs/qa-evidence/server-commands.txt`
- `docs/qa-evidence/server-http.txt`

## Verdict and handoff

**PASS.** The updated assembled integration branch satisfies the phase 1 QA gate. No application/configuration changes are requested. Commit this report and evidence with `test(qa): report phase 1 rerun [TASK-005]`.
