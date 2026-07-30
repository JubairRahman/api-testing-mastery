# Day 01 - Exercises

## Exercise 1

### Q1. Why are we using `{{baseUrl}}` instead of a full URL?

**My Answer**

We are using `{{baseUrl}}` to make API testing easier and more efficient.

**Correct Answer**

Using environment variables makes the collection reusable across different environments (Development, Staging, Production). If the server URL changes, only the environment variable needs to be updated instead of every request.

---

### Q2. Why is GET the correct method?

**My Answer**

To fetch the users, GET is the correct method.

**Correct Answer**

GET is used to retrieve data from the server without modifying it. It is a safe and read-only HTTP method.

---

### Q3. Which headers did Postman add automatically?

**My Answer**

No idea.

**Correct Answer**

Common automatically generated headers include:

- User-Agent
- Accept
- Accept-Encoding
- Connection

Depending on the request, Postman may also generate:

- Content-Length
- Host

These are generated automatically by Postman or the HTTP client.

---

### Q4. Which headers were disabled?

**My Answer**

- Cache-Control
- Postman-Token

**Review**

✅ Correct.

These headers are available but disabled by default.

---

### Q5. Why is the Body empty?

**My Answer**

Because there is no POST(create/update) request sent.

**Correct Answer**

GET requests are designed to retrieve resources only. The server already knows which resource to return from the URL, so no request body is required.

---

### Q6. Why is No Auth selected?

**My Answer**

The request does not require authorization.

**Review**

✅ Correct.

JSONPlaceholder is a public API and does not require authentication.

---

### Q7. What does HTTP 200 mean?

**My Answer**

The request was sent successfully and fetched the desired data.

**Correct Answer**

HTTP 200 OK means the server successfully processed the request and returned a successful response.

---

### Q8. Is 25 ms response time good?

**My Answer**

Yes.

**Correct Answer**

Yes.

Generally:

- Excellent: <100 ms
- Good: 100–300 ms
- Acceptable: 300–1000 ms
- Slow: >1000 ms

25 ms is an excellent response time.

---

### Q9. What is the response size?

**My Answer**

253 KB

**Review**

Verify this value from Postman. (Your earlier screenshot showed around **2.93 KB**, so double-check the exact value.)

---

### Q10. Why should a QA Engineer care about response size?

**My Answer**

No idea.

**Correct Answer**

Response size affects:

- Application performance
- Network usage
- Mobile data consumption
- Page loading speed

If an endpoint returns unnecessary data, it may slow down the application.

---

### Q11. Why is the Content-Type header important?

**My Answer**

No idea.

**Correct Answer**

The `Content-Type` header tells the client what format the response body is in.

Examples:

- application/json
- text/html
- application/xml

Without the correct Content-Type, the client may not correctly interpret the response.

---

### Q12. Is the response body an array or an object?

**My Answer**

Array

**Review**

✅ Correct.

---

### Q13. How do you know it is an array?

**My Answer**

The array is defined by [] and the object is defined by {}.

**Review**

✅ Correct.

The response structure is:

Array

↓

Object

↓

Key-Value Pairs

---

# Lessons Learned

- Environment variables make collections reusable.
- GET requests retrieve data.
- HTTP 200 indicates a successful request.
- Response headers provide metadata.
- Response size affects performance.
- Arrays use `[]`.
- Objects use `{}`.

# Day 02 - Exercises

## Exercise 2

### What it the difference between `GET/users` and `GET/users/1`?

**My Answer**

- `/users` returns a collection (array).
- `/users/1` returns a single resource object.

# Exercise - Day 03

## Tasks Completed

- Parsed JSON Responses
- Accessed Object Properties
- Accessed Nested Objects
- Accessed Arrays
- Wrote Basic Assertions

---

## Skills Practiced

- pm.response.json()
- pm.expect()
- pm.test()
- Objects
- Arrays

---

## Outcome

Successfully validated JSON responses using JavaScript assertions.

# Exercise - Day 04

## Tasks Completed

- Validate Response Length
- Validate User Information
- Validate Nested Objects
- Validate Company Details
- Validate Email Format
- Validate Website Format

---

## Skills Practiced

- forEach()
- Array Iteration
- Nested Object Validation
- Response Validation

---

## Outcome

Successfully validated multiple users using automated assertions.

# Exercise - Day 05

## Tasks Completed

- Create POST Request
- Validate Status Code
- Validate Response Body
- Validate Generated ID
- Learn JSONPlaceholder Limitations

---

## Skills Practiced

- POST Method
- Response Validation
- Status Code Validation
- Dynamic Request Body

---

## Outcome

Successfully created resources and validated API responses.

# Exercise - Day 06

## Tasks Completed

- Generate Random Employee Data
- Use Dynamic Variables
- Save Environment Variables
- Create Pre-request Scripts
- Validate Generated Data

---

## Skills Practiced

- pm.environment.set()
- Random Data Generation
- JavaScript Variables
- Template Literals

---

## Outcome

Successfully automated request data generation using Postman.

# Exercise - Day 07

## Tasks Completed

### Positive Testing

- Login API
- Save Access Token
- Save Refresh Token
- Access Protected Endpoint
- Validate User Information

---

### Negative Testing

- Invalid Token
- Empty Token
- Missing Authorization
- Invalid Login Credentials

---

## Skills Practiced

- Authentication Testing
- Authorization
- Bearer Token
- Environment Variables
- Positive Testing
- Negative Testing

---

## Outcome

Successfully implemented a complete authentication workflow using Postman.
