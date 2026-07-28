# Day 03 – Query Parameters & Filtering

## Objectives

- Learn query parameters
- Filter collections
- Use the Params tab
- Understand variables
- Access nested JSON

---

## Key Concepts

### Query Parameter

A query parameter is a key-value pair appended to the URL after `?` to filter, search, sort, or paginate data.

Examples:

- `/users?id=1`
- `/posts?userId=1`
- `/posts?_limit=5`

### Path Parameter vs Query Parameter

| Path Parameter                 | Query Parameter                  |
| ------------------------------ | -------------------------------- |
| Identifies a specific resource | Filters or modifies a collection |
| `/users/1`                     | `/users?id=1`                    |

---

## JavaScript Notes

### const

Creates a variable.

### Dot Notation

Used to access object properties.

Example:

`user.company.name`

---

## Summary

Today I learned how query parameters filter API data and how to read nested JSON objects using JavaScript.
