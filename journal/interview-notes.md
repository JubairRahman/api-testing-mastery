# Interview Notes

> A concise revision guide covering the concepts learned from Modules 01–07.

---

# Module 01 – API Fundamentals

## What is an API?

Application Programming Interface that allows two systems to communicate.

---

## What is REST?

Representational State Transfer.

An architectural style for designing stateless web services.

---

## What is an Endpoint?

A specific URL used to access a resource.

Example

```
GET /users
```

---

## What is a Resource?

An object or collection exposed by an API.

Example

```
/users
/posts
/comments
```

---

## What is JSON?

JavaScript Object Notation.

The most common data format used by REST APIs.

---

## HTTP Methods

| Method | Purpose        |
| ------ | -------------- |
| GET    | Retrieve data  |
| POST   | Create data    |
| PUT    | Replace data   |
| PATCH  | Partial update |
| DELETE | Delete data    |

---

# Module 02 – Variables

## Why use Variables?

- Reusable
- Easy maintenance
- Multiple environments
- Avoid hardcoding

---

## Variable Types

- Global
- Collection
- Environment
- Local

---

## Common Variables

```
{{baseUrl}}

{{accessToken}}

{{userId}}

{{postId}}
```

---

# Module 03 – JavaScript & Postman Scripts

## Parse Response

```javascript
const response = pm.response.json();
```

---

## Response Status

```javascript
pm.response.code;
```

---

## Response Time

```javascript
pm.response.responseTime;
```

---

## Common Assertions

```javascript
pm.expect(value).to.eql();

pm.expect(value).to.exist;

pm.expect(value).to.be.a("string");

pm.expect(value).to.include();

pm.expect(value).to.not.be.empty;
```

---

## Loop

```javascript
users.forEach(function (user) {});
```

---

## Access Object

```javascript
user.name;
```

---

## Access Array

```javascript
users[0];
```

---

# Module 04 – Authentication

## Authentication vs Authorization

Authentication

Who are you?

Authorization

What can you access?

---

## Common Authentication Methods

- No Auth
- API Key
- Basic Auth
- Bearer Token
- JWT

---

## Access Token

Used to access protected APIs.

---

## Refresh Token

Used to generate a new Access Token.

---

## Authorization Header

```
Authorization: Bearer <token>
```

---

## Save Token

```javascript
pm.environment.set("accessToken", response.accessToken);
```

---

# Module 05 – Data Driven Testing

## Supported Data Files

- CSV
- JSON

---

## Why?

Execute the same request with multiple datasets.

---

## Benefits

- Faster testing
- Reusable
- Less duplication

---

# Module 06 – Collection Runner

## Purpose

Execute a collection automatically.

---

## Can Run With

- CSV
- JSON
- Environment
- Iterations

---

## Benefits

- Regression Testing
- Smoke Testing
- Bulk Execution

---

# Module 07 – Newman

## What is Newman?

Postman's Command Line Runner.

---

## Install

```bash
npm install -g newman
```

---

## Run Collection

```bash
newman run Collection.json
```

---

## Run with Environment

```bash
newman run Collection.json -e Environment.json
```

---

## HTML Report

```bash
newman run Collection.json \
-r cli,htmlextra
```

---

# Frequently Asked Interview Questions

## Difference between PUT and PATCH?

PUT replaces the entire resource.

PATCH updates only specific fields.

---

## Difference between 401 and 403?

401 → Authentication failed.

403 → Authenticated but no permission.

---

## Difference between 200 and 201?

200 → Success.

201 → Resource created.

---

## Difference between POST and PUT?

POST creates a resource.

PUT replaces an existing resource.

---

## Why use Environment Variables?

To avoid hardcoding values and support multiple environments.

---

## Why use Bearer Token?

To securely access protected APIs after authentication.

---

## Why use Postman?

- API Testing
- Automation
- Debugging
- Documentation
- Collaboration

---

## Why use Newman?

- CLI execution
- CI/CD integration
- Automated regression testing
- HTML reporting

---

## QA Engineer's API Validation Checklist

✅ Status Code

✅ Response Body

✅ Headers

✅ Response Time

✅ Required Fields

✅ Data Types

✅ Error Messages

✅ Authentication

✅ Authorization

✅ Negative Scenarios

---

# Quick Revision

REST → Stateless Architecture

JSON → Data Format

GET → Read

POST → Create

PUT → Replace

PATCH → Partial Update

DELETE → Remove

200 → OK

201 → Created

400 → Bad Request

401 → Unauthorized

403 → Forbidden

404 → Not Found

500 → Internal Server Error

JWT → JSON Web Token

Bearer → Access Token

Environment → Reusable Variables

Newman → Postman CLI

CSV → Data-Driven Testing

Collection Runner → Execute Multiple Iterations

---

> 💡 Tip:
> In API interviews, don't just mention the status code. Explain **why** it should be returned, what you would validate in the response, and which negative scenarios you would test. That's what distinguishes an experienced QA engineer from someone who has only memorized definitions.
