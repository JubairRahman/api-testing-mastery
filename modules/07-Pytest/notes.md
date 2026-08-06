# 📝 Python Fundamentals Notes

![Python](https://img.shields.io/badge/Python-3.8+-3776AB?logo=python)
![Pytest](https://img.shields.io/badge/Pytest-Learning-0A9EDC)
![Status](https://img.shields.io/badge/Progress-Day_02-success)

---

# 🎯 Objective

Build a strong Python foundation required for API Automation using Pytest.

---

# 📚 Topics Covered

## ✅ Variables

Variables store values in memory.

```python
name = "Jubair"
experience = 2
```

---

## ✅ Data Types

| Type       | Example                 |
| ---------- | ----------------------- |
| String     | `"QA Engineer"`         |
| Integer    | `200`                   |
| Float      | `3.14`                  |
| Boolean    | `True`                  |
| List       | `["Postman", "Pytest"]` |
| Dictionary | `{"name":"Jubair"}`     |

---

## ✅ Lists

Ordered collection of items.

```python
skills = ["Postman", "Newman", "Pytest"]
```

Access items using index.

```python
skills[0]
```

---

## ✅ Dictionaries

Store data as key-value pairs.

```python
user = {
    "name": "Jubair",
    "role": "QA Engineer"
}
```

Access values by key.

```python
user["name"]
```

---

## ✅ Nested JSON Navigation

Example:

```python
response["users"][0]["email"]
```

Navigation pattern:

Dictionary → List → Dictionary → Value

---

## ✅ Conditional Statements

Python uses:

- if
- elif
- else

Example:

```python
status_code = 200

if status_code == 200:
    print("Success")
else:
    print("Failed")
```

---

## ✅ Comparison Operators

| Operator | Meaning               |
| -------- | --------------------- |
| ==       | Equal                 |
| !=       | Not Equal             |
| >        | Greater Than          |
| <        | Less Than             |
| >=       | Greater Than or Equal |
| <=       | Less Than or Equal    |

---

## ✅ Logical Operators

### and

Both conditions must be True.

```python
if status == 200 and content == "application/json":
```

---

### or

At least one condition must be True.

```python
if status == 200 or status == 201:
```

---

### not

Reverses a Boolean value.

```python
if not logged_in:
```

---

# 💡 QA Examples

```python
if response.status_code == 200:
    print("API Passed")
```

```python
if "users" in body:
    print("Users Found")
```

```python
if response.status_code == 200 and "token" in body:
    print("Login Passed")
```

---

# 📌 Key Takeaways

- Variables store values.
- Lists use indexes.
- Dictionaries use keys.
- JSON is navigated using dictionaries and lists.
- `=` assigns values.
- `==` compares values.
- Conditions control program flow.
