# Authentication

> "Authentication verifies who you are. Authorization determines what you are allowed to access."

---

# Overview

Authentication is the process of verifying the identity of a user, client, or system before granting access to protected resources.

Almost every production API requires some form of authentication.

---

# Authentication vs Authorization

| Authentication        | Authorization        |
| --------------------- | -------------------- |
| Who are you?          | What can you access? |
| Login                 | Permissions          |
| Identity Verification | Access Control       |

Example

1. Login with username and password.
2. Receive an access token.
3. Use the token to access protected APIs.

---

# Common Authentication Methods

## No Authentication

Used for:

- Public APIs
- Demo APIs
- Health Checks

Example

GET /posts

---

## API Key

Client sends an API key in the request.

Example Header

```
x-api-key: YOUR_API_KEY
```

Advantages

- Easy to implement

Disadvantages

- Less secure if exposed

---

## Basic Authentication

Credentials are Base64 encoded.

```
Authorization: Basic xxxxxxxxx
```

Example

Username

```
admin
```

Password

```
123456
```

---

## Bearer Token

Most common authentication mechanism.

```
Authorization: Bearer eyJhbGc...
```

Bearer tokens are typically issued after a successful login.

---

## JWT (JSON Web Token)

A JWT consists of three parts:

Header

Payload

Signature

Example

```
xxxxx.yyyyy.zzzzz
```

Advantages

- Stateless
- Lightweight
- Widely supported

---

# Access Token

Used to access protected resources.

Characteristics

- Short-lived
- Sent with every protected request
- Stored temporarily

Example

```
Authorization: Bearer {{accessToken}}
```

---

# Refresh Token

Used to obtain a new access token.

Characteristics

- Longer lifetime
- Never used for accessing resources directly

---

# Login Flow

Client

↓

POST /login

↓

Server validates credentials

↓

Returns Access Token

↓

Client stores token

↓

Protected Request

↓

Authorization: Bearer Token

↓

Response 200 OK

---

# Postman Workflow

Step 1

Login Request

↓

Step 2

Save Token

```
const response = pm.response.json();

pm.environment.set("accessToken", response.accessToken);
```

↓

Step 3

Protected Request

Authorization

Bearer Token

```
{{accessToken}}
```

---

# Common Status Codes

200 OK

Successful authentication

201 Created

User registered

400 Bad Request

Invalid request

401 Unauthorized

Authentication failed

403 Forbidden

Authenticated but not authorized

404 Not Found

Resource not found

500 Internal Server Error

Unexpected server issue

---

# QA Validation Checklist

✔ Status Code

✔ Response Time

✔ Token Exists

✔ Token Format

✔ User Information

✔ Expiration

✔ Required Headers

✔ Error Messages

---

# Negative Test Scenarios

Invalid Username

Invalid Password

Missing Password

Missing Username

Missing Authorization Header

Expired Token

Malformed Token

Invalid API Key

Missing API Key

Access Protected Resource without Login

---

# Common Mistakes

❌ Hardcoding Tokens

❌ Saving Tokens in GitHub

❌ Ignoring Expiration

❌ Confusing 401 and 403

❌ Forgetting "Bearer"

---

# Best Practices

- Store tokens in environments.
- Never commit secrets.
- Test positive and negative scenarios.
- Validate authentication failures.
- Use separate environments for Dev, QA, and Production.

---

# Interview Questions

What is Authentication?

Difference between Authentication and Authorization?

What is JWT?

Difference between Access Token and Refresh Token?

Why use Bearer Tokens?

Difference between 401 and 403?

---

# Key Takeaways

Authentication confirms identity before granting access.

Bearer Token is the most common authentication mechanism for REST APIs.

QA engineers should validate both successful and failed authentication scenarios.
