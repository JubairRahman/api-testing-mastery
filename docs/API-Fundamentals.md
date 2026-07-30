# API Fundamentals

> "An API is a contract between software systems."

---

# Overview

Application Programming Interface (API) is a set of rules that allows two or more software systems to communicate with each other.

Instead of directly accessing another application's database or internal logic, applications interact through APIs using predefined endpoints and request/response formats.

---

# Why APIs Matter

Modern software is built around APIs.

Examples include:

- Mobile Applications
- Web Applications
- Banking Systems
- Healthcare Platforms
- Payment Gateways
- Cloud Services

Without APIs, systems cannot efficiently exchange data.

---

# Types of APIs

## REST API

The most widely used API architecture.

Characteristics:

- Stateless
- Resource-based
- HTTP methods
- JSON responses

Example

GET /users

---

## SOAP API

XML-based messaging protocol.

Usually found in enterprise and legacy systems.

---

## GraphQL

Allows clients to request only the data they need.

Example

query {
users {
name
email
}
}

---

# API Components

An API consists of:

- Base URL
- Endpoint
- HTTP Method
- Headers
- Parameters
- Request Body
- Response Body
- Status Code

Example

GET https://api.example.com/users/10

Base URL

https://api.example.com

Endpoint

/users/10

Method

GET

---

# Request

A request contains:

- URL
- Method
- Headers
- Parameters
- Body

---

# Response

A response contains:

- Status Code
- Headers
- Response Body
- Response Time

Example

HTTP/1.1 200 OK

{
"id":1,
"name":"John"
}

---

# JSON

JSON (JavaScript Object Notation) is the standard data format for REST APIs.

Object

{
"name":"John"
}

Array

[
{
"id":1
}
]

---

# API Lifecycle

Client

↓

Request

↓

Server

↓

Database

↓

Response

↓

Client

---

# Best Practices

- Use HTTPS
- Validate responses
- Verify status codes
- Check response schema
- Test positive and negative scenarios
- Store reusable values in variables

---

# Common Mistakes

- Hardcoding URLs
- Ignoring response body
- Skipping negative testing
- Not validating response time
- Assuming all APIs behave the same

---

# Interview Questions

### What is an API?

### Difference between API and Web Service?

### What is REST?

### What is JSON?

### What is an endpoint?

### What is a resource?

---

# Key Takeaways

- APIs enable communication between systems.
- REST APIs commonly exchange JSON.
- QA engineers validate requests, responses, and API behavior.
