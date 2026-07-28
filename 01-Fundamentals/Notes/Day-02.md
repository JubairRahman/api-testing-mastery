# The HTTP Request-Response Lifecycle

**Every API request follows this path**

┌──────────────┐
│ Postman │
└──────┬───────┘
│
│ 1. HTTP Request
▼
┌──────────────┐
│ API Server │
└──────┬───────┘
│
│ 2. Business Logic / Query
▼
┌──────────────┐
│ Database │
└──────┬───────┘
│
│ 3. HTTP Response
▼
┌──────────────┐
│ Postman │
└──────────────┘

# Day 02 - Path Parameters & Single Resource

## Objectives

- Learn Path Parameters
- Understand Resource vs Collection
- Test a single user endpoint
- Write assertions for a JSON object

---

## Key Concepts

### Resource

A resource is an individual entity exposed by an API, such as a user, product, or order.

### Collection

A collection is a list of resources.

Example:

GET /users

### Single Resource

A single resource returns one object.

Example:

GET /users/1

### Path Parameter

A path parameter is a dynamic value in the URL used to identify a specific resource.

Example:

/users/{id}

---

## What I Learned Today

- Collections return arrays.
- Single resources return objects.
- Path parameters identify specific resources.
- Assertions can validate response data.
- Environment variables make requests reusable.

---

## Interview Questions

**1. What is a path parameter?**

_Answer:_ A path parameter is a dynamic value in the URL that identifies a specific resource.

```
Example:
GET /users/1
```

Here, `1` is the path parameter because it specifies which user the client wants to retrieve.

**2. What is the difference between a collection and a resource?**

_Answer:_ A resource is a single entity exposed by an API, such as one user, one product, or one order.

A collection is a group of resources of the same type.

```
Example:
GET /users
→ Returns a collection of users.

GET /users/1
→ Returns a single user resource.
```

**3. Why should environment variables be used?**
_Answer:_ Environment variables are used to make API requests reusable and maintainable.

Instead of hardcoding values like URLs, tokens, or IDs, we store them in variables so the same collection can run in Development, Staging, or Production environments without modifying every request.

**4. What happens when a resource does not exist?**
_Answer:_ If the requested resource does not exist, the server usually returns HTTP 404 Not Found.
Depending on the API implementation, the response body may be empty or may contain an error message describing the problem.

## Summary

Today I learned how to retrieve a single resource using a path parameter and validate the returned object using Postman test scripts.
