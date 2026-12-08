class ApiError extends Error {
  constructor(status, code, message, details) { super(message); this.status = status; this.code = code; this.details = details; }
}
function toResponse(error) {
  if (error instanceof ApiError) return { status: error.status, body: { error: { code: error.code, message: error.message, ...(error.details && { details: error.details }) } } };
  return { status: 500, body: { error: { code: "INTERNAL", message: "Something went wrong" } } };
}
console.log(JSON.stringify(toResponse(new ApiError(404, "NOT_FOUND", "Product 9 not found"))));
console.log(JSON.stringify(toResponse(new ApiError(400, "VALIDATION", "Invalid product", [{ field: "price", message: "must be positive" }]))));
console.log(JSON.stringify(toResponse(new TypeError("cannot read properties of undefined"))));
