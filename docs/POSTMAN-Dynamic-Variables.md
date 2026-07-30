# Postman Dynamic Variables

## Purpose

Dynamic variables generate random data during request execution.

Useful for:

- Registration APIs
- Employee APIs
- User Creation
- Testing Duplicate Data

---

# Common Variables

| Variable                 | Example        |
| ------------------------ | -------------- |
| {{$randomFirstName}}     | John           |
| {{$randomLastName}}      | Smith          |
| {{$randomEmail}}         | abc@test.com   |
| {{$randomPhoneNumber}}   | 123456789      |
| {{$randomCity}}          | London         |
| {{$randomCountry}}       | Canada         |
| {{$randomJobTitle}}      | QA Engineer    |
| {{$randomLoremSentence}} | Lorem ipsum... |
| {{$randomInt}}           | 456            |

---

# Example

```
{
    "name":"{{$randomFirstName}}",
    "email":"{{$randomEmail}}",
    "city":"{{$randomCity}}"
}
```

---

# Notes

Not every documented variable is supported in every Postman version.

Always verify generated values before relying on them.
