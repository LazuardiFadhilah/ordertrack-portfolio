# QA Report 004: Production Smoke Test & Preview Env

**Date:** 2026-11-15
**Target FE:** https://ordertrack-fe.vercel.app
**Target BE:** https://ordertrack-be.vercel.app
**Environment:** Production & Vercel Preview Configured

---

## 1. Executive Summary

- **Option A (Autopilot Bug Hunt & Smoke Test):** `PASS` (9/9 automated checks succeeded). All 6 seeded roles authenticated, set cookie `HttpOnly; SameSite=Lax; Secure`, and verified profile against `/api/auth/me`.
- **Option B (Vercel Preview Environment Setup):** `PASS`. Added missing `API_SERVER_URL` on FE preview, and `MONGODB_URI`, `JWT_SECRET`, `AUTH_COOKIE_SECURE` on BE preview.

---

## 2. Test Execution Breakdown

| # | Test Case | Target / Account | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| 1 | Production Auth Login | `admin@example.test` | 200 OK + `HttpOnly` cookie | 200 OK (`Dummy ADMIN User`) | `PASS` |
| 2 | Production Auth Login | `sales@example.test` | 200 OK + `HttpOnly` cookie | 200 OK (`Dummy SALES User`) | `PASS` |
| 3 | Production Auth Login | `purchasing@example.test` | 200 OK + `HttpOnly` cookie | 200 OK (`Dummy PURCHASING User`) | `PASS` |
| 4 | Production Auth Login | `ga@example.test` | 200 OK + `HttpOnly` cookie | 200 OK (`Dummy GA User`) | `PASS` |
| 5 | Production Auth Login | `ar@example.test` | 200 OK + `HttpOnly` cookie | 200 OK (`Dummy AR User`) | `PASS` |
| 6 | Production Auth Login | `ap@example.test` | 200 OK + `HttpOnly` cookie | 200 OK (`Dummy AP User`) | `PASS` |
| 7 | Profile Verification | `GET /api/auth/me` with cookie | 200 OK matching email | 200 OK profile verified | `PASS` |
| 8 | Unauthenticated Guard | `GET /api/auth/me` (no cookie) | 401 Unauthorized | 401 Unauthorized | `PASS` |
| 9 | Invalid Credentials | `POST /api/auth/login` (bad pwd) | 401 Unauthorized | 401 Unauthorized | `PASS` |
| 10 | Logout Session Clear | `POST /api/auth/logout` | 200 OK + clear cookie | 200 OK (`Max-Age=0`) | `PASS` |

---

## 3. UI & Responsiveness Inspection

- **Login Page (`/login`):** Rendered clean on desktop (1512px) and mobile viewport (375px).
- **Typography & Accessibility:** Montserrat sans-serif, semantic HTML structure, proper ARIA attributes (`aria-expanded`, `aria-describedby`), clean input contrast, no horizontal overflow.

---

## 4. Vercel Preview Environment Status

- **`ordertrack-fe` Preview:** `API_SERVER_URL=https://ordertrack-be.vercel.app`
- **`ordertrack-be` Preview:** `MONGODB_URI`, `JWT_SECRET`, `AUTH_COOKIE_SECURE=true`

All preview deployment branches will now connect correctly to Atlas MongoDB and proxy `/api/*` requests to BE.
