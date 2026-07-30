# Part 1 - Collection Variables

### You already know:

`Environment Variables`

### Today you'll learn:

`Collection Variables`

---

## What's the Difference?

### Environment Variable

Works across many collections.

**Example:**

- `baseUrl`

**Different environments:**

- Development
- QA
- Staging
- Production

### Collection Variable

Works only inside one collection.

**Example:**

- `collectionName` = API Testing Mastery
- `studentName` = JUBU
- `course` = API Testing

> **Note:** No other collection can access these variables.

---

## 🏋️ Exercise 1

Inside your collection, create these variables:

| Variable    | Value               |
| :---------- | :------------------ |
| **trainer** | ChatGPT             |
| **student** | JUBU                |
| **course**  | API Testing Mastery |

Now create a request:

```http
GET {{baseUrl}}/posts
```

In the Tests Tab( Script) write:

```JavaScript
console.log("Trainer:", pm.collectionVariables.get("trainer"));
console.log("Student:", pm.collectionVariables.get("student"));
console.log("Course:", pm.collectionVariables.get("course"));
```

In POSTMAN console the output is:

```text
Trainer: AI
Executer: JUBU
Course: API Testing Mastery
```

# Part 2 - Collection Runner

This is where Postman becomes powerful.

Imagine you have:

- `GET Users`
- `GET Posts`
- `POST Create User`
- `DELETE User`

Instead of opening and clicking **Send** on each request manually...

### How to execute:

`Collection` ➔ `Run`

Postman executes everything automatically!

---

## 🏋️ Exercise 2

Run your entire collection using the Runner.

**Observe and check the following:**

- [ ] **Total requests** executed
- [ ] **Passed tests** count
- [ ] **Failed tests** count
- [ ] **Execution time** (total duration)

> 📸 _Take a screenshot of your Runner results once complete._

---

# Part 3 - Collection Variables vs Environment Variables

> 💡 **Interview Tip:** This is a very common question in QA and API testing interviews!

| Feature         | Collection Variable                          | Environment Variable                                |
| :-------------- | :------------------------------------------- | :-------------------------------------------------- |
| **Scope**       | Restricted to **one** specific collection    | Accessible across **multiple** collections          |
| **Primary Use** | Project-specific constants or localized data | Environment-specific data (Dev, QA, Prod)           |
| **Best For**    | Request-specific configs, collection tokens  | Switching Base URLs (`{{baseUrl}}`), dynamic tokens |
