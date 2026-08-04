# 💼 Newman Reporting - Interview Notes

## Reporter Types

| Reporter | Purpose                 |
| -------- | ----------------------- |
| CLI      | Terminal output         |
| HTML     | Human-readable report   |
| JSON     | Machine-readable report |
| JUnit    | CI/CD integration       |

---

## Key Commands

Generate HTML report

```bash
-r cli,htmlextra
```

Generate JSON report

```bash
-r json
```

Generate JUnit report

```bash
-r junit
```

Generate all reports

```bash
-r cli,htmlextra,json,junit
```

---

## Interview Questions

### What is Newman?

Newman is the command-line runner for Postman collections.

---

### Why use Newman?

- Automation
- CI/CD
- Scheduled execution
- Reporting

---

### Why use multiple reporters?

Different report formats serve different audiences:

- Developers
- QA Engineers
- Automation Tools
- CI/CD Pipelines
