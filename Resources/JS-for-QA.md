# Dot Notation

Dot notation is used to access properties inside a JavaScript object.

Example:

```javascript
const user = {
  id: 1,
  name: "Leanne Graham",
  address: {
    city: "Gwenborough",
  },
};

user.id; // 1
user.name; // Leanne Graham
user.address.city; // Gwenborough
```

## Rule

Each dot (`.`) moves one level deeper into the object.

Example:

user → address → city

# Arrays in JavaScript

## What is an Array?

An array is an ordered collection of values.

Example:

```javascript
const users = [
  { id: 1, name: "Leanne Graham" },
  { id: 2, name: "Ervin Howell" },
];
```

## Accessing Elements

Arrays use zero-based indexing.

```javascript
users[0]; // First element
users[1]; // Second element
```

## Length

```javascript
users.length;
```

Returns the total number of elements in the array.

## Combining Arrays and Objects

```javascript
users[0].name;
users[1].company.name;
```

This accesses properties inside objects stored within an array.

# JavaScript Cheat Sheet for API Testing

## Variable

```javascript
const user = pm.response.json();
```

Stores the response.

---

## Object

Starts with:

```json
{}
```

Example:

```javascript
user.name;
user.email;
user.company.name;
```

Objects DO NOT use `forEach()`.

---

## Array

Starts with:

```json
[]
```

Example:

```javascript
users[0].name;
users[1].email;
```

Arrays use `forEach()`.

Example:

```javascript
users.forEach(function (user) {
  console.log(user.name);
});
```

---

## Rule

If the response starts with:

`{`

→ Object

If the response starts with:

`[`

→ Array
