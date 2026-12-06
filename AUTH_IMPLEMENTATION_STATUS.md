# Authentication Implementation Status

## Current authentication

- FastAPI + SQLAlchemy
- Argon2 password hashing
- JWT sessions protected by CSRF tokens
- Registration is controlled by `ALLOW_REGISTRATION`
- Registration currently creates a session immediately

Email verification and Google sign-in are **not implemented**.

## Pending

- Email verification and resend functionality
- SMTP/email provider integration
- Unverified-account access restrictions
- Google OAuth authorization and callback
- Google sign-in frontend
- Database migration
- Security tests

## Required configuration

Configure these values server-side; never expose secrets in frontend variables:

- SMTP host, port, username, password, and sender address
- Google OAuth client ID and client secret
- Backend callback URI and frontend authorized origin

## Safe implementation order

1. Select the email provider and Google OAuth application; configure secrets only in the backend environment.
2. Design a migration that preserves existing accounts, then add verification state and hashed, expiring, single-use token storage.
3. Implement and test registration delivery, verification, resend, expiration, and verified-account login/access enforcement. Do not issue sessions to pending email/password accounts.
4. Implement Google OAuth state/nonce validation, token signature/audience/issuer/expiry checks, verified-email enforcement, and safe account linking.
5. Add frontend pending/resend states and Google sign-in/cancellation/error handling.
6. Run focused migration, auth, token-expiry, duplicate-account, OAuth-state, and UI tests; verify provider delivery and OAuth only with configured credentials.
