# 🌐 HTTP Status Codes – Complete QA Reference Guide

![HTTP](https://img.shields.io/badge/HTTP-Status%20Codes-blue?style=for-the-badge)
![QA](https://img.shields.io/badge/QA-Focus-success?style=for-the-badge)
![Interview](https://img.shields.io/badge/Interview-Ready-orange?style=for-the-badge)

> A professional, practical reference for QA Engineers, API Testers, and Developers.

---

## 📊 Status Code Classes Overview

| Class   | Range   | Category      | Badge                                                            | Meaning                                              |
| ------- | ------- | ------------- | ---------------------------------------------------------------- | ---------------------------------------------------- |
| **1xx** | 100–199 | Informational | ![1xx](https://img.shields.io/badge/1xx-Informational-lightgrey) | Request received, processing continues               |
| **2xx** | 200–299 | Success       | ![2xx](https://img.shields.io/badge/2xx-Success-brightgreen)     | Request successfully received, understood & accepted |
| **3xx** | 300–399 | Redirection   | ![3xx](https://img.shields.io/badge/3xx-Redirection-blue)        | Further action needed to complete the request        |
| **4xx** | 400–499 | Client Error  | ![4xx](https://img.shields.io/badge/4xx-Client%20Error-orange)   | Request contains bad syntax or cannot be fulfilled   |
| **5xx** | 500–599 | Server Error  | ![5xx](https://img.shields.io/badge/5xx-Server%20Error-red)      | Server failed to fulfill a valid request             |

---

## 🔵 1xx – Informational

| Code    | Name     | Description                                                                            | When You See It                          |
| ------- | -------- | -------------------------------------------------------------------------------------- | ---------------------------------------- |
| **100** | Continue | Server has received the request headers and the client should proceed to send the body | Large file uploads, expect: 100-continue |

> 💡 Rarely tested in day-to-day API testing, but good to know.

---

## 🟢 2xx – Success

| Code    | Name       | Description                                           | QA Notes                                       |
| ------- | ---------- | ----------------------------------------------------- | ---------------------------------------------- |
| **200** | OK         | Standard successful response                          | Most common success code for GET, PUT, PATCH   |
| **201** | Created    | Resource successfully created                         | Expected after POST (check `Location` header)  |
| **202** | Accepted   | Request accepted for processing but not completed yet | Async operations                               |
| **204** | No Content | Success but no response body                          | Common after DELETE or PUT with no return data |

---

## 🔄 3xx – Redirection

| Code    | Name              | Description                                 | QA Notes                                         |
| ------- | ----------------- | ------------------------------------------- | ------------------------------------------------ |
| **301** | Moved Permanently | Resource has permanently moved to a new URL | SEO & caching impact                             |
| **302** | Found             | Temporary redirect                          | Old standard (prefer 307/308 in modern APIs)     |
| **304** | Not Modified      | Resource not modified since last request    | Caching / conditional requests (`If-None-Match`) |

---

## 🟠 4xx – Client Errors

| Code    | Name                   | Description                                               | Common Causes                                           |
| ------- | ---------------------- | --------------------------------------------------------- | ------------------------------------------------------- |
| **400** | Bad Request            | Server cannot process the request due to client error     | Invalid JSON, missing required fields, wrong data types |
| **401** | Unauthorized           | Authentication is required and has failed or not provided | Missing/invalid token, wrong credentials                |
| **403** | Forbidden              | Server understood the request but refuses to authorize it | Valid auth but insufficient permissions                 |
| **404** | Not Found              | Requested resource does not exist                         | Wrong endpoint, deleted resource, incorrect ID          |
| **405** | Method Not Allowed     | HTTP method is not supported for this resource            | Using POST on a GET-only endpoint                       |
| **409** | Conflict               | Request conflicts with current state of the resource      | Duplicate entry, version conflict                       |
| **415** | Unsupported Media Type | Payload format is not supported                           | Sending XML when API expects JSON                       |
| **429** | Too Many Requests      | Rate limit exceeded                                       | Missing rate-limit headers handling                     |

---

## 🔴 5xx – Server Errors

| Code    | Name                  | Description                                           | Common Causes                              |
| ------- | --------------------- | ----------------------------------------------------- | ------------------------------------------ |
| **500** | Internal Server Error | Generic server-side error                             | Unhandled exceptions, bugs in backend code |
| **502** | Bad Gateway           | Server acting as gateway received invalid response    | Upstream service down or misconfigured     |
| **503** | Service Unavailable   | Server temporarily unable to handle the request       | Overload, maintenance                      |
| **504** | Gateway Timeout       | Gateway did not receive timely response from upstream | Timeout between services                   |

---

## ✅ QA Focus – What You Must Always Validate

| Checkpoint          | What to Check                                  | Why It Matters                      |
| ------------------- | ---------------------------------------------- | ----------------------------------- |
| **Status Code**     | Exact expected code (200, 201, 400, 404…)      | Primary assertion in every test     |
| **Error Message**   | Clear, meaningful, consistent message          | Helps debugging & client experience |
| **Response Body**   | Structure, data types, required fields         | Contract testing                    |
| **Error Structure** | Standard error format (code, message, details) | Consistency across API              |
| **Headers**         | `Content-Type`, `Location`, rate-limit headers | Completeness of response            |
| **Response Time**   | Within acceptable SLA                          | Performance baseline                |

### Recommended Test Assertions (Postman Example)

```javascript
pm.test("Status code is 200", () => {
    pm.response.to.have.status(200);
});

pm.test("Response has correct structure", () => {
    const json = pm.response.json();
    pm.expect(json).to.have.property("id");
    pm.expect(json).to.have.property("title");
});



1xx  →  ℹ️  Informational
2xx  →  ✅  Success
3xx  →  🔄  Redirection
4xx  →  ⚠️  Client Error
5xx  →  🔥  Server Error



```
