# API Guide

## Authentication flow

1. Create an account with `POST /api/auth/register/`.
2. Obtain an access/refresh token pair with `POST /api/auth/token/`.
3. Send the access token in the `Authorization: Bearer` header.
4. Refresh an expired access token with `POST /api/auth/token/refresh/`.

## Task lifecycle

A task starts with `todo`. It can move to `in_progress` and then `done`.
The API does not enforce a fixed transition order; clients may update the status
to any supported choice.

## Data ownership

Every task is associated with the authenticated user. List queries are scoped
to that user, and newly created tasks are assigned to the current account.
