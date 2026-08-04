# 🚀 Newman Concepts

> **Module:** 06 - Newman
> **Repository:** API Engineering Lab
> **Author:** Jubu Rahman

---

## 📖 What is Newman?

Newman is the official **command-line collection runner** for Postman.

It allows QA Engineers to execute Postman collections outside of the Postman application, making it suitable for automation, scheduled executions, and CI/CD pipelines.

---

# 🎯 Why Use Newman?

- Execute Postman collections from the terminal
- Automate API testing
- Support Data-Driven Testing
- Integrate with CI/CD pipelines
- Generate professional execution reports
- Run regression and smoke test suites

---

# 📦 Installation

Install Newman globally:

```bash
npm install -g newman
```

Verify installation:

```bash
newman -v
```

---

# 📂 Basic Collection Execution

Run the entire collection:

```bash
newman run collection.json
```

---

# 📂 Run a Specific Folder

```bash
newman run collection.json \
--folder "Authentication"
```

Only the requests inside the specified folder will execute.

---

# 🌍 Run with Environment

```bash
newman run collection.json \
-e environment.json
```

Environment variables are loaded during execution.

---

# 📊 Data-Driven Testing

Execute a collection using CSV data:

```bash
newman run collection.json \
-d employees.csv
```

Each row in the CSV becomes one iteration.

Example:

| CSV Row | Newman Iteration |
| ------- | ---------------- |
| Row 1   | Iteration 1      |
| Row 2   | Iteration 2      |
| Row 3   | Iteration 3      |

---

# 🔄 Iteration Data

Useful Postman APIs:

```javascript
pm.iterationData.get("firstName");
```

```javascript
pm.info.iteration;
```

```javascript
pm.info.iterationCount;
```

Example:

```javascript
const firstName = pm.iterationData.get("firstName");
```

---

# 📊 Newman Reporters

## 🖥 CLI Reporter

```bash
-r cli
```

Purpose:

- Terminal output
- Quick feedback

---

## 🌐 HTML Reporter

Install:

```bash
npm install -g newman-reporter-htmlextra
```

Run:

```bash
-r cli,htmlextra
```

Export:

```bash
--reporter-htmlextra-export reports/html/report.html
```

Provides:

- Execution summary
- Request details
- Assertions
- Response time
- Test statistics

---

## 📄 JSON Reporter

Built into Newman.

```bash
-r json
```

Export:

```bash
--reporter-json-export reports/json/report.json
```

Purpose:

- Machine-readable output
- Dashboards
- Automation tools

---

## 📑 JUnit Reporter

Built into Newman.

```bash
-r junit
```

Export:

```bash
--reporter-junit-export reports/junit/report.xml
```

Purpose:

- Jenkins
- GitHub Actions
- Azure DevOps
- GitLab CI

Root XML tag:

```xml
<testsuites>
```

---

# 📈 Generate Multiple Reports

```bash
newman run collection.json \
-r cli,htmlextra,json,junit \
--reporter-htmlextra-export reports/html/report.html \
--reporter-json-export reports/json/report.json \
--reporter-junit-export reports/junit/report.xml
```

One execution generates multiple report formats.

---

# 📁 Recommended Folder Structure

```text
06-newman/
│
├── collections/
├── environments/
├── datasets/
├── reports/
│   ├── html/
│   ├── json/
│   ├── junit/
│   └── README.md
│
├── README.md
├── concepts.md
├── labs.md
├── notes.md
└── interview-notes.md
```

---

# ⭐ Best Practices

- Keep collections modular.
- Store datasets separately.
- Generate reports into dedicated folders.
- Use descriptive report names.
- Version-control collections, not generated reports.
- Use environment files for different deployments.

---

# ⚠ Common Issues

| Problem                | Solution                                 |
| ---------------------- | ---------------------------------------- |
| 404 Not Found          | Verify the endpoint URL                  |
| CSV not iterating      | Use `-d dataset.csv`                     |
| HTML report missing    | Install `newman-reporter-htmlextra`      |
| Entire collection runs | Use `--folder`                           |
| Reporter not working   | Use `-r cli,htmlextra` (no extra spaces) |
| Report file missing    | Ensure the destination folder exists     |

---

# 📌 Commands Cheat Sheet

| Task            | Command                                   |
| --------------- | ----------------------------------------- |
| Run Collection  | `newman run collection.json`              |
| Run Folder      | `--folder "Folder"`                       |
| Use Environment | `-e environment.json`                     |
| Use CSV Dataset | `-d employees.csv`                        |
| CLI Reporter    | `-r cli`                                  |
| HTML Reporter   | `-r cli,htmlextra`                        |
| JSON Reporter   | `-r json`                                 |
| JUnit Reporter  | `-r junit`                                |
| Export HTML     | `--reporter-htmlextra-export report.html` |
| Export JSON     | `--reporter-json-export report.json`      |
| Export XML      | `--reporter-junit-export report.xml`      |

---

# 🎯 Learning Outcomes

After completing Module 06, you should be able to:

- Execute Postman collections using Newman
- Run individual folders
- Use environment files
- Perform data-driven testing
- Access iteration data using `pm.iterationData`
- Generate HTML, JSON, and JUnit reports
- Produce multiple reports from a single execution
- Organize Newman projects professionally
- Explain Newman concepts confidently in interviews
