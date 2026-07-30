# REST Principles

> "REST is an architectural style for designing scalable web services."

---

# REST

REST stands for:

Representational State Transfer

Introduced by:

Roy Fielding (2000)

---

# REST Constraints

1. Client-Server

Client and server remain independent.

---

2. Stateless

Each request contains everything required.

The server does not remember previous requests.

---

3. Cacheable

Responses may be cached.

---

4. Uniform Interface

Consistent endpoint design.

Example

/users

/users/1

/posts

/posts/10

---

5. Layered System

Clients don't know whether they're communicating with the main server or an intermediary.

---

6. Code on Demand (Optional)

Server may send executable code.

Rarely used.

---

# HTTP Methods

GET

Retrieve resources

POST

Create resources

PUT

Replace resources

PATCH

Partially update resources

DELETE

Delete resources

---

# REST Resource Example

/users

Collection

/users/5

Single Resource

/users/5/posts

Nested Resource

---

# URI Best Practices

Good

/users/15/orders

Bad

/getUsersByID?id=15

---

# Idempotency

GET

Yes

PUT

Yes

DELETE

Yes

POST

No

PATCH

Usually No

---

# Best Practices

- Use nouns instead of verbs.
- Keep URIs simple.
- Use meaningful status codes.
- Use versioning.
- Return JSON.

---

# Interview Questions

What makes an API RESTful?

Difference between PUT and PATCH?

What is Stateless?

What is Idempotency?
