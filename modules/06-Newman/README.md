# Newman

## Overview

This module demonstrates how to execute Postman collections using **Newman**, the official Postman Command Line Collection Runner.

Newman enables API test automation outside the Postman GUI and is widely used in CI/CD pipelines, regression testing, smoke testing, and automated API validation.

---

# Learning Objectives

After completing this module, you will be able to:

- Install Newman
- Execute Postman collections
- Execute specific folders
- Execute collections using environments
- Perform Data-Driven Testing using CSV/JSON
- Generate execution reports
- Integrate Newman with automation pipelines

---

# Folder Structure

```
06-Newman
│
├── README.md
├── collections/
├── environments/
├── datasets/
├── reports/
│   ├── html/
│   ├── json/
│   └── junit/
└── scripts/
```

---

# Installation

Install Newman globally:

```bash
npm install -g newman
```

Verify installation:

```bash
newman -v
```

---

# Running an Entire Collection

```bash
newman run collections/api-testing-mastery.postman_collection.json
```

---

# Running a Specific Folder

```bash
newman run collections/api-testing-mastery.postman_collection.json \
--folder "03 Authentication"
```

---

# Running with Environment

```bash
newman run collections/api-testing-mastery.postman_collection.json \
-e environments/qa.postman_environment.json
```

---

# Running Data-Driven Tests

```bash
newman run collections/api-testing-mastery.postman_collection.json \
-d datasets/employees.csv
```

---

# Running Folder + Environment + Dataset

```bash
newman run collections/api-testing-mastery.postman_collection.json \
--folder "08 - Data-Driven Testing" \
-e environments/qa.postman_environment.json \
-d datasets/employees.csv
```

---

# Expected Output

```
Iterations : 5
Requests : 5
Assertions : 20
Failed : 0
Average Response Time : 292ms
```

---

# Learning Outcome

This module demonstrates:

- CLI execution
- Folder execution
- Environment execution
- CSV Data-Driven Testing
- Professional API automation workflow

---

# Next Topics

- HTML Reports
- JUnit Reports
- JSON Reports
- Shell Scripts
- GitHub Actions
- Jenkins Integration
