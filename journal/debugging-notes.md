# Debugging Notes

## Problem

ReferenceError: user is not defined

Root Cause

The response JSON was not parsed.

Incorrect

pm.expect(user.name)...

Correct

const user = pm.response.json();

---

## Problem

pm.environment is not a function

Root Cause

Used the wrong API.

Incorrect

pm.environment(...)

Correct

pm.environment.set(...)
