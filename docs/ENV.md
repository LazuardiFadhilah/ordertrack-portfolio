# Environment and deployment

Two repos, two Vercel projects. Nothing is deployed from this orchestration repo.

| App | Repo | Production URL |
|---|---|---|
| FE | `~/Code/ordertrack-fe` (`origin` GitHub) | https://ordertrack-fe.vercel.app |
| BE | `~/Code/ordertrack-be` (`origin` GitHub) | https://ordertrack-be.vercel.app |

The browser only talks to the FE origin. `next.config.mjs` rewrites `/api/*` to `API_SERVER_URL`, so auth cookies stay first-party (`SameSite=Lax` works, no CORS middleware needed).

Environment files contain names only in git. Values live in local untracked `.env` files and in the matching Vercel project settings. Never commit values.

## Environment variable ownership

| Variable | Owner | Scope | Vercel project | Purpose |
|---|---|---|---|---|
| `API_SERVER_URL` | FE / DevOps | Build-time, server-side only | FE | Destination of the Next.js `/api/*` rewrite. Never prefix with `NEXT_PUBLIC_`. |
| `MONGODB_URI` | BE / DevOps | Runtime secret | BE | MongoDB Atlas connection string. |
| `JWT_SECRET` | BE / DevOps | Runtime secret | BE | JWT signing secret. Empty locally until generated; production has its own value. |
| `JWT_EXPIRES_IN` | BE | Runtime config | BE | JWT lifetime; defaults to `1h` when empty. |
| `AUTH_COOKIE_NAME` | BE | Runtime config | BE | Auth cookie name; defaults to `ordertrack_session` when empty. |
| `AUTH_COOKIE_SECURE` | BE / DevOps | Runtime config | BE | `true` in production (HTTPS). |
| `CORS_ORIGIN` | BE / DevOps | Runtime config | BE | Reserved; unused while the FE proxies `/api`. |
| `PORT` | BE | Local only | — | Local listener port. Vercel supplies the serverless runtime. |
| `SEED_PASSWORD` | BE / DevOps | Local only, never deployed | — | Shared password for dummy users created by `npm run seed:users`. |
| `STORAGE_*` | BE / DevOps | Future runtime secret | BE (future) | Reserved for phase upload dokumen. |
| `CRON_SECRET` | BE / DevOps | Future runtime secret | BE (future) | Reserved for `/api/cron/reminders`. |

Reserved names exist so later phases use a documented server-side namespace. The baseline configures no storage and no cron.

## Project settings

### FE project (`ordertrack-fe`)

- Root Directory: repo root
- Framework preset: Next.js
- Build: `npm run build`; local check `npm run check && npm test`
- `API_SERVER_URL=https://ordertrack-be.vercel.app` (Production)

### BE project (`ordertrack-be`)

- Root Directory: repo root
- Framework preset: Other (Node function)
- Serverless entry: `api/index.js` — wraps the Express app and opens the Atlas connection before routing; returns `503` when the database is unreachable
- `vercel.json` routes every path to `api/index.js`
- Local server: `npm start` (Express listener, no serverless wrapper)

## Deploy

```text
cd ~/Code/ordertrack-be && vercel --prod --yes
cd ~/Code/ordertrack-fe && vercel --prod --yes
```

Deploy BE first when the FE rewrite target changes; `API_SERVER_URL` is read at build time.

## Seed dummy users (Atlas)

```text
cd ~/Code/ordertrack-be
npm run seed:users        # node --env-file=.env scripts/seed-users.js
```

Creates one user per role (`SALES`, `PURCHASING`, `GA`, `AR`, `AP`, `ADMIN`) with emails `<role>@example.test`, all sharing `SEED_PASSWORD`. Idempotent: it deletes those six emails and re-inserts. Never run inside test/build commands.

## Atlas network access

Vercel functions connect from arbitrary egress IPs, so the Atlas access list must allow them (currently open). If login returns `500` with `[db] connection failed` in `vercel logs`, the access list is the first thing to check.
