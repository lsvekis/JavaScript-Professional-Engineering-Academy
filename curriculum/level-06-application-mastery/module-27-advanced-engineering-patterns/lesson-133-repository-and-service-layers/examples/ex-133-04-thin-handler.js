class NotFound extends Error {}
class Invalid extends Error {}
const service = {
  getMember(id) {
    if (!Number.isInteger(id)) throw new Invalid("id must be a whole number");
    if (id !== 1) throw new NotFound("Member " + id + " not found");
    return { id: 1, name: "Ada" };
  }
};
function handle(req) {
  try { return { status: 200, body: service.getMember(Number(req.params.id)) }; }
  catch (e) {
    if (e instanceof Invalid) return { status: 400, body: { error: e.message } };
    if (e instanceof NotFound) return { status: 404, body: { error: e.message } };
    return { status: 500, body: { error: "Internal error" } };
  }
}
for (const id of ["1", "7", "x"]) { const r = handle({ params: { id } }); console.log(r.status, r.body); }
