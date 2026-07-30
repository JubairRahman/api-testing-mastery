# Variables

> "Variables make API tests reusable, maintainable, and environment-independent."

---

# Overview

Variables store reusable values that can be referenced throughout Postman collections.

Instead of hardcoding values, use variables to make requests portable across environments.

---

# Why Variables Matter

Without Variables

```
https://dummyjson.com/users
```

With Variables

```
{{baseUrl}}/users
```

Changing environments only requires updating one value.

---

# Variable Scopes

| Scope       | Description                               |
| ----------- | ----------------------------------------- |
| Global      | Available everywhere                      |
| Collection  | Available within a collection             |
| Environment | Available within the selected environment |
| Local       | Exists only during request execution      |

---

# Common Variables

```
{{baseUrl}}

{{accessToken}}

{{refreshToken}}

{{userId}}

{{postId}}

{{email}}
```

---

# Setting Variables

Environment

```
pm.environment.set("userId", 5);
```

Collection

```
pm.collectionVariables.set("token", "abc123");
```

Global

```
pm.globals.set("apiVersion", "v1");
```

---

# Reading Variables

```
pm.environment.get("userId");
```

```
pm.collectionVariables.get("token");
```

---

# Dynamic Values

```
{{$randomFirstName}}

{{$randomEmail}}

{{$randomPhoneNumber}}

{{$randomInt}}

{{$randomCity}}
```

---

# Best Practices

✔ Use Environment Variables

✔ Avoid Hardcoded URLs

✔ Keep Variable Names Consistent

✔ Store Tokens Securely

✔ Use camelCase

Examples

```
baseUrl

accessToken

refreshToken

employeeId
```

---

# Common Mistakes

❌ Hardcoding URLs

❌ Saving Secrets in GitHub

❌ Using Globals Unnecessarily

❌ Inconsistent Naming

---

# Interview Questions

Why use variables?

Difference between Global and Environment Variables?

When should Collection Variables be used?

How do you store access tokens?
