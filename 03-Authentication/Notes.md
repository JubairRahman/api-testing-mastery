# HTTP Request Methods

HTTP defines a set of request methods to indicate the desired action to be performed for a given resource. Although they can also be nouns, these request methods are sometimes referred to as HTTP verbs. Each of them implements a different semantic, but some common features are shared by a group of them: e.g. a request method can be safe, idempotent, or cacheable.

## 1. HTTP GET [![Idempotent Badge](https://img.shields.io/badge/Idempotent-Yes-green?style=for-the-badge)](https://en.wikipedia.org/wiki/Idempotence) [![Safe Badge](https://img.shields.io/badge/Safe-Yes-blue?style=for-the-badge)](https://developer.mozilla.org/en-US/docs/Glossary/Safe) [![Cacheable Badge](https://img.shields.io/badge/Cacheable-Yes-orange?style=for-the-badge)](https://developer.mozilla.org/en-US/docs/Glossary/Cacheable)

- **Definition:** Retrieves a resource from the server.
- **Idempotent:** Yes. Multiple identical requests return the same result.
- **Safe:** Yes. It does not cause any side effects.
- **Cacheable:** Yes. The response can be cached.

## 2. HTTP PUT [![Idempotent Badge](https://img.shields.io/badge/Idempotent-Yes-green?style=for-the-badge)](https://en.wikipedia.org/wiki/Idempotence) [![Update/Create Badge](https://img.shields.io/badge/Update_Create-Yes-blue?style=for-the-badge)](https://en.wikipedia.org/wiki/PUT) [![Cacheable Badge](https://img.shields.io/badge/Cacheable-Yes-orange?style=for-the-badge)](https://developer.mozilla.org/en-US/docs/Glossary/Cacheable)

- **Definition:** Updates or creates a resource.
- **Idempotent:** Yes. Multiple identical requests will update the same resource.
- **Cacheable:** Yes. The response can be cached.

## 3. HTTP POST [![Idempotent Badge](https://img.shields.io/badge/Idempotent-No-red?style=for-the-badge)](https://en.wikipedia.org/wiki/Idempotence) [![Create Badge](https://img.shields.io/badge/Create-Yes-blue?style=for-the-badge)](https://en.wikipedia.org/wiki/POST)

- **Definition:** Used to create new resources.
- **Idempotent:** No. Two identical POST requests may duplicate resource creation.
- **Cacheable:** No.

## 4. HTTP DELETE [![Idempotent Badge](https://img.shields.io/badge/Idempotent-Yes-green?style=for-the-badge)](https://en.wikipedia.org/wiki/Idempotence) [![Cacheable Badge](https://img.shields.io/badge/Cacheable-Yes-orange?style=for-the-badge)](https://developer.mozilla.org/en-US/docs/Glossary/Cacheable)

- **Definition:** Used to delete a resource.
- **Idempotent:** Yes. Multiple identical requests will delete the same resource.
- **Cacheable:** Yes. The response can be cached.

## 5. HTTP PATCH

- **Definition:** Applies partial modifications to a resource.
- **Idempotent:** No.
- **Cacheable:** Yes.

## 6. HTTP HEAD [![Safe Badge](https://img.shields.io/badge/Safe-Yes-blue?style=for-the-badge)](https://developer.mozilla.org/en-US/docs/Glossary/Safe) [![Cacheable Badge](https://img.shields.io/badge/Cacheable-Yes-orange?style=for-the-badge)](https://developer.mozilla.org/en-US/docs/Glossary/Cacheable)

- **Definition:** Asks for a response identical to a GET request but without the response body.
- **Safe:** Yes. It does not cause any side effects.
- **Cacheable:** Yes. The response can be cached.

## 7. HTTP CONNECT

- **Definition:** Establishes a tunnel to the server identified by the target resource.
- **Idempotent:** No.
- **Safe:** No.
- **Cacheable:** No.

## 8. HTTP OPTIONS

- **Definition:** Describes the communication options for the target resource.
- **Idempotent:** Yes.
- **Safe:** Yes.
- **Cacheable:** Yes.

## 9. HTTP TRACE

- **Definition:** Performs a message loop-back test along the path to the target resource.
- **Idempotent:** Yes.
- **Safe:** Yes.
- **Cacheable:** Yes.
