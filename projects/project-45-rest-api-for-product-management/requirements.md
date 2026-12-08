# REST API for Product Management: requirements

## Problem

An API is a contract: clients rely on its URLs, status codes and error shapes. Writing the API as a pure function from request to response means every rule (a missing product is 404, invalid data is 422 with field messages, a wrong method is 405 with an Allow header) can be tested without starting a server, and the same function can be served by node:http.

## User stories

- As a client developer, I want predictable status codes and error shapes.
- As a shop owner, I want to add, change and remove products.
- As a tester, I want to test the API without starting a server.

## Functional requirements

1. Routes: GET /health, GET and POST /products, GET, PATCH and DELETE /products/:id.
2. An unknown path is 404; a known path with the wrong method is 405 with an Allow header.
3. Products need a name (1–60 characters), a price of at least 0 and a whole stock of at least 0; category defaults to 'other'.
4. POST returns 201 with a Location header; PATCH validates only the fields sent; DELETE returns 204 with no body.
5. A body that is not JSON is 400; invalid fields are 422 with { error, fields }.
6. GET /products supports ?category= and ?limit= and ?page=, with an X-Total-Count header.

## Acceptance criteria

- [ ] POST /products with {"name":"Mug","price":8,"stock":5} returns 201 and Location: /products/4.
- [ ] PATCH /products/2 with {"price":-1} returns 422 and the price message.
- [ ] PUT /products/1 returns 405 with Allow: GET, PATCH, DELETE.
- [ ] GET /products?limit=2&page=2 returns 1 product and X-Total-Count: 3.
