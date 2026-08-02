# 🧪 Labs

![Postman](https://img.shields.io/badge/Postman-Labs-orange?style=flat-square)

## ✅ Lab 01 — Employee Registration

**Objective**

Create an employee using external CSV data.

**Result**

✔ Passed

---

## ✅ Lab 02 — Collection Runner

**Objective**

Execute the request with multiple CSV records.

**Result**

✔ Passed

---

## ✅ Lab 03 — Newman Execution

**Command**

```bash
newman run collection.json \
-d employees.csv
```

**Result**

- Iterations: 5
- Requests: 5
- Assertions: 20
- Failed: 0

✔ Passed

---

## 📌 Key Learnings

- CSV variables are automatically replaced.
- One request can validate multiple datasets.
- Newman executes each CSV row as one iteration.
