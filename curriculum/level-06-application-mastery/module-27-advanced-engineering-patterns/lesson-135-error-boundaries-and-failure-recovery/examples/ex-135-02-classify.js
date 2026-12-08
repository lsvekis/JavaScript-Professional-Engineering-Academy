class AppError extends Error { constructor(message, status) { super(message); this.status = status; } }
function respond(fn) {
  try { return { status: 200, body: fn() }; }
  catch (e) {
    if (e instanceof AppError) return { status: e.status, body: { error: e.message } };
    console.log("REPORT bug:", e.constructor.name);
    return { status: 500, body: { error: "Something went wrong. Please try again." } };
  }
}
console.log(respond(() => "ok"));
console.log(respond(() => { throw new AppError("Class is full", 409); }));
console.log(respond(() => null.name));
