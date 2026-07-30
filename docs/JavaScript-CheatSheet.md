# JavaScript Cheat Sheet

## Parse JSON

```javascript
const response = pm.response.json();
```

---

## Status Code

```javascript
pm.response.code;
```

---

## Response Time

```javascript
pm.response.responseTime;
```

---

## Length

```javascript
users.length;
```

---

## Access Object

```javascript
user.name;
```

```javascript
user.address.city;
```

---

## Access Array

```javascript
users[0];
```

```javascript
users[3];
```

---

## forEach

```javascript
users.forEach(function (user) {});
```

---

## if

```javascript
if (user.id > 0) {
}
```

---

## Assertions

```javascript
pm.expect(value).to.eql(10);
```

```javascript
pm.expect(value).to.exist;
```

```javascript
pm.expect(value).to.be.a("string");
```

```javascript
pm.expect(value).to.not.be.empty;
```

```javascript
pm.expect(value).to.include("@");
```

---

## Common Assertions

```
.eql()

.exist

.include()

.above()

.below()

.empty

.null

.true

.false
```
