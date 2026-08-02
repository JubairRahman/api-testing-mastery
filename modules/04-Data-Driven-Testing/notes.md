## What is Data-Driven Testing?

- Data-Driven Testing (DDT) is a testing approach where the same test logic is executed multiple times using different input data.
  > Instead of changing the request manually, the data source changes while the test remains the same.

# 📝 Notes

![Learning](https://img.shields.io/badge/Learning-Journal-success?style=flat-square)

## 💡 Key Learnings

- `pm.iterationData` accesses the current CSV/JSON row.
- CSV values are treated as strings.
- Use `Number()` for numeric comparisons.
- Use `=== "true"` to convert string values into booleans.
- Newman executes one iteration per data row.

---

## 🐞 Mistakes & Fixes

### Issue

Expected **201**, received **400 Bad Request**.

**Reason**

CSV dataset was not supplied.

**Fix**

Run Newman using:

```bash
newman run collection.json -d employees.csv
```

---

### Issue

Status comparison failed.

**Reason**

Compared a string with a number.

**Fix**

```javascript
const expectedStatus = Number(pm.iterationData.get("expectedStatus"));
```

---

## 🚀 Interview Tips

- Explain what `pm.iterationData` does.
- Know the difference between `pm.environment` and `pm.iterationData`.
- Understand why type conversion is important.
- Be able to explain Data-Driven Testing with a real example.
