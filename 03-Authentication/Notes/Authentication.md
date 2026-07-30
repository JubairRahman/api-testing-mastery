# Authentication

## Overview

Authentication is the process of verifying the identity of a user, application, or system before granting access to protected resources.

In API Testing, authentication ensures that only authorized users can access secured endpoints.

---

# Authentication vs Authorization

## Authentication

Authentication answers the question:

> **Who are you?**

Examples:

- Username & Password
- API Key
- Bearer Token
- OAuth 2.0

---

## Authorization

Authorization answers the question:

> **What are you allowed to do?**

Example:

- Doctor can update patient records.
- Nurse can only view patient records.
- Admin can delete records.

---

# Common Authentication Methods

## 1. No Authentication

Public APIs that do not require login.

Example:

GET /users

---

## 2. Basic Authentication

Uses a username and password encoded in Base64.

Example:

Authorization: Basic dXNlcjpwYXNzd29yZA==

---

## 3. API Key

A unique key provided by the API provider.

Example:

x-api-key: YOUR_API_KEY

---

## 4. Bearer Token (JWT)

The client first logs in and receives an Access Token.

Example:

Authorization: Bearer eyJhbGc...

---

## 5. OAuth 2.0

Commonly used by:

- Google
- GitHub
- Microsoft
- Facebook

---

# Access Token

An Access Token is a temporary credential used to access protected APIs.

Example:

Authorization: Bearer {{accessToken}}

---

# Refresh Token

A Refresh Token is used to request a new Access Token after the current Access Token expires.

---

# Authentication Workflow

User Login
↓
Receive Access Token
↓
Save Token
↓
Access Protected API
↓
Logout or Refresh Token

---

# HTTP Status Codes

| Code | Meaning               |
| ---- | --------------------- |
| 200  | OK                    |
| 201  | Created               |
| 400  | Bad Request           |
| 401  | Unauthorized          |
| 403  | Forbidden             |
| 404  | Not Found             |
| 500  | Internal Server Error |

---

# Best Practices

- Store tokens in Environment Variables.
- Never hardcode tokens.
- Never commit real tokens to GitHub.
- Perform both Positive and Negative Testing.
- Validate API responses according to the API contract.

---

# Summary

Authentication verifies identity, while Authorization controls permissions.

Understanding authentication is essential for testing secure APIs.

Authentication Workflow

├── POST Login
│ │
│ ├── Body
│ ├── Tests
│ │ ├── Save accessToken
│ │ └── Save refreshToken
│
├── GET Current User
│ │
│ ├── Authorization
│ │ Bearer {{accessToken}}
│ └── Tests
│
├── GET User Profile
│ │
│ ├── Authorization
│ │ Bearer {{accessToken}}
│ └── Tests
│
└── POST Logout
│
├── Authorization
│ Bearer {{accessToken}}
└── Tests
