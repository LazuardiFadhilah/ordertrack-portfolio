# Environment and deployment baseline

This project uses two Vercel projects. The client project is rooted at `/client`; the server project is rooted at `/server` and serves the serverless entry at `/server/api/index.js`.

Environment files contain names only. Put values in local untracked `.env` files or in the matching Vercel project settings. Never commit those values.

## Environment variable ownership

| Variable | Owner | Scope | Vercel project | Purpose |
|---|---|---|---|---|
| `API_SERVER_URL` | FE / DevOps | Client build configuration; server-side only | Client | Destination for the Next.js `/api/*` rewrite. Do not prefix with `NEXT_PUBLIC_`; browser code uses same-origin `/api/*`. |
| `MONGODB_URI` | BE / DevOps | Server runtime secret | Server | MongoDB Atlas connection string. |
| `JWT_SECRET` | BE / DevOps | Server runtime secret | Server | JWT signing secret. |
| `JWT_EXPIRES_IN` | BE | Server runtime configuration | Server | JWT lifetime configuration. |
| `AUTH_COOKIE_NAME` | BE | Server runtime configuration | Server | Name of the httpOnly authentication cookie. |
| `AUTH_COOKIE_SECURE` | BE / DevOps | Server runtime configuration | Server | Secure-cookie behavior by environment. |
| `CORS_ORIGIN` | BE / DevOps | Server runtime configuration | Server | Allowed origin for direct API access. |
| `PORT` | BE | Local server runtime only | Server (local only) | Local HTTP listener port; Vercel supplies the serverless runtime. |
| `STORAGE_PROVIDER` | BE / DevOps | Future server runtime configuration | Server (future) | Storage provider selector; storage is out of scope for this baseline. |
| `STORAGE_BUCKET` | BE / DevOps | Future server runtime configuration | Server (future) | Storage bucket or container name. |
| `STORAGE_REGION` | BE / DevOps | Future server runtime configuration | Server (future) | Storage region when required by the selected provider. |
| `STORAGE_ENDPOINT` | BE / DevOps | Future server runtime configuration | Server (future) | Storage API endpoint when required by the selected provider. |
| `STORAGE_ACCESS_KEY_ID` | BE / DevOps | Future server runtime secret | Server (future) | Storage access identifier. |
| `STORAGE_SECRET_ACCESS_KEY` | BE / DevOps | Future server runtime secret | Server (future) | Storage access secret. |
| `CRON_SECRET` | BE / DevOps | Future server runtime secret | Server (future) | Secret for the future `/api/cron/reminders` protection. |

The current baseline does not configure storage or Cron. Their variable names are reserved so later phases use a documented server-side namespace.

## Vercel project setup

### Client project

- Root Directory: `/client`
- Framework preset: Next.js
- Install Command: `npm install`
- Build Command: `npm run build`
- Output: Next.js default output
- Local start check: `npm start`
- No `client/vercel.json` is required; the Next.js preset supplies the default build and routing behavior.

`API_SERVER_URL` is consumed by the client project's `next.config.mjs` rewrite configuration. It is not a browser-exposed variable. The client calls the API through same-origin `/api/*` paths as required by `SPEC.md`.

### Server project

- Root Directory: `/server`
- Framework preset: Other
- Install Command: `npm install`
- Build Command: `npm run check`
- Local start check: `npm start`
- Serverless entry: `/server/api/index.js`
- Vercel does not run the local `npm start` process; it invokes the function generated from `api/index.js`.

`server/vercel.json` routes requests to `api/index.js` and uses the Vercel Node runtime. The server scaffold must provide the documented `check` and `start` scripts; no compile step is required for the JavaScript serverless entry.

## Local checks

Run package commands from each project root:

```text
cd client
npm install
npm run build
npm start
```

```text
cd server
npm install
npm run check
npm start
```

The client and server use separate dependency installs and separate Vercel projects. No production deployment is part of this baseline. The client config is `client/next.config.mjs`; no duplicate `next.config.js` is kept.
