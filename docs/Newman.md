# Newman

## What is Newman?

Newman is the official command-line Collection Runner for Postman.

It allows API collections to be executed outside the Postman GUI, making it ideal for automation, regression testing, CI/CD pipelines, and scheduled executions.

---

# Why Newman?

Using Postman manually is suitable for development and debugging.

However, executing hundreds of requests manually is inefficient.

Newman provides:

- Automation
- Repeatability
- Report Generation
- CI/CD Integration
- Command Line Execution
- Data-Driven Testing

---

# Architecture

```
Developer

↓

Postman Collection

↓

Export Collection

↓

Newman

↓

API Server

↓

Assertions

↓

Reports
```

---

# Installation

Install globally

```bash
npm install -g newman
```

Check installation

```bash
newman -v
```

---

# Basic Commands

Run collection

```bash
newman run collection.json
```

Run with environment

```bash
newman run collection.json \
-e environment.json
```

Run specific folder

```bash
newman run collection.json \
--folder "Authentication"
```

Run with CSV

```bash
newman run collection.json \
-d employees.csv
```

Run with JSON dataset

```bash
newman run collection.json \
-d employees.json
```

---

# Frequently Used Options

| Option            | Description             |
| ----------------- | ----------------------- |
| run               | Execute a collection    |
| -e                | Environment             |
| -d                | Data file               |
| --folder          | Execute only one folder |
| --iteration-count | Number of iterations    |
| --delay-request   | Delay between requests  |
| -r                | Reporter                |
| --bail            | Stop on first failure   |
| --verbose         | Detailed output         |

---

# Data-Driven Testing

CSV Example

```
firstName,lastName,email
Emily,Johnson,emily@test.com
John,Smith,john@test.com
```

Request

```json
{
  "firstName": "{{firstName}}",
  "lastName": "{{lastName}}",
  "email": "{{email}}"
}
```

Newman Command

```bash
newman run collection.json \
-d employees.csv
```

---

# Reports

Supported reporters

- CLI
- JSON
- JUnit XML
- HTML (htmlextra)

Example

```bash
newman run collection.json \
-r cli,json
```

---

# Common Use Cases

## Smoke Testing

Execute critical APIs before deployment.

---

## Regression Testing

Run the complete API suite before every release.

---

## CI/CD

Execute API collections automatically after every code push.

---

## Scheduled Testing

Run collections every night using automation pipelines.

---

# Best Practices

- Organize collections into folders.
- Keep environments separate.
- Store secrets securely.
- Use CSV/JSON for data-driven testing.
- Keep test scripts reusable.
- Generate reports after every execution.
- Version control collections.
- Do not hardcode tokens.

---

# Common Errors

## Collection not found

Cause

Incorrect file path.

Solution

Verify the collection path.

---

## Environment not found

Cause

Wrong environment path.

Solution

Verify the exported environment.

---

## CSV not loading

Cause

Wrong file location.

Solution

Verify dataset path.

---

## Variable not resolved

Cause

Variable missing.

Solution

Verify environment variables or CSV headers.

---

# Advantages

- Fast
- Lightweight
- Free
- Automation Friendly
- CI/CD Ready
- Supports Reporting
- Data-Driven Execution
- Platform Independent

---

# Limitations

- Requires exported collections
- CLI knowledge required
- No visual debugging like Postman GUI

---

# Real Project Workflow

Developer Push

↓

GitHub

↓

GitHub Actions

↓

Newman

↓

HTML Report

↓

QA Review

↓

Deployment

---

# Interview Questions

## Beginner

### What is Newman?

Newman is Postman's official command-line Collection Runner used to automate API testing.

---

### Why use Newman instead of Postman GUI?

Because Newman supports automation, CI/CD integration, reporting, scheduled execution, and data-driven testing.

---

### How do you install Newman?

```bash
npm install -g newman
```

---

### How do you verify installation?

```bash
newman -v
```

---

### How do you run a collection?

```bash
newman run collection.json
```

---

### How do you execute a specific folder?

```bash
newman run collection.json --folder "Authentication"
```

---

### How do you execute using an environment?

```bash
newman run collection.json -e qa.postman_environment.json
```

---

### How do you perform Data-Driven Testing?

Using the `-d` option with CSV or JSON files.

---

### What reporters does Newman support?

CLI, JSON, JUnit XML, and HTML (via htmlextra).

---

## Intermediate

- Difference between Collection Runner and Newman?
- Why is Newman preferred in CI/CD?
- Explain `--folder`, `-e`, `-d`, and `-r`.
- What is `--bail`?
- What happens if an environment variable is missing?
- How do you debug Newman failures?

---

## Advanced

- Explain Newman integration with GitHub Actions.
- Explain Newman integration with Jenkins.
- How would you design a reusable regression pipeline?
- How do you manage multiple environments?
- How do you securely manage API keys?
- How would you generate and archive HTML reports?

---

# Summary

Newman extends Postman from a GUI testing tool into a professional API automation framework.

It enables automated execution, reporting, data-driven testing, and CI/CD integration, making it an essential tool for modern QA engineers.
