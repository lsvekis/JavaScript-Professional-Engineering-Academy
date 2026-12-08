// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/crm.js")));
const { CONTACTS, DEALS, MOVES, PROBABILITY, STAGES, canMove, createCrm, createRepository, daysBetween, followUps, forecast, searchDeals, validateContact } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: Repositories return copies and assign ids", () => {
  same((() => { const r = createRepository(CONTACTS, 'c'); const a = r.get('c1'); a.name = 'Changed'; const added = r.add({ name: 'Lee Park', email: 'lee@example.com' }); const u = r.update('c2', { company: 'Harbor Cafe' }); let err = ''; try { r.update('c99', {}); } catch (e) { err = e.message; } return [r.get('c1').name, added.id, u.company, u.name, r.remove('c3'), r.remove('c3'), r.all().length, err, CONTACTS.length]; })(), ["Mira Chen", "c5", "Harbor Cafe", "Tom Alvarez", true, false, 4, "No record c99.", 4]);
});
test("Stage 1: Contact validation", () => {
  same([validateContact({ name: '', email: 'nope' }, CONTACTS), validateContact({ name: 'Mira', email: 'MIRA@example.com' }, CONTACTS), validateContact({ name: 'Lee', email: 'lee@example.com' }, CONTACTS)], [["Name is required.", "Enter a valid email like name@example.com."], ["That email is already a contact."], []]);
});
test("Stage 2: Allowed moves", () => {
  same([canMove('lead', 'qualified'), canMove('lead', 'won'), canMove('proposal', 'qualified'), canMove('won', 'lost'), canMove('nope', 'lead')], [true, false, true, false, false]);
});
test("Stage 2: The CRM service", () => {
  same((() => { let today = '2026-06-15'; const crm = createCrm({ contacts: createRepository(CONTACTS, 'c'), deals: createRepository(DEALS, 'd'), clock: () => today }); const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; const moved = crm.moveDeal('d3', 'qualified'); today = '2026-06-16'; const added = crm.addDeal({ contactId: 'c4', title: ' Repairs ', value: '900' }); const p = crm.pipeline(); return [moved.history, moved.lastContact, added, msg(() => crm.moveDeal('d3', 'won')), msg(() => crm.addDeal({ contactId: 'zz', title: 'x', value: 1 })), msg(() => crm.addDeal({ contactId: 'c1', title: ' ', value: 1 })), msg(() => crm.addDeal({ contactId: 'c1', title: 'x', value: 0 })), Object.values(p).map((x) => x.length), p.qualified[0].contact.name]; })(), [[{"from": "lead", "to": "qualified", "on": "2026-06-15"}], "2026-06-15", {"contactId": "c4", "title": "Repairs", "value": 900, "stage": "lead", "lastContact": "2026-06-16", "history": [], "id": "d7"}, "Cannot move a deal from qualified to won.", "Choose a contact.", "Give the deal a title.", "Value must be more than 0.", [2, 2, 1, 1, 1], "Tom Alvarez"]);
});
test("Stage 3: Forecast", () => {
  same([forecast(DEALS), forecast([])], [{"open": 26900, "weighted": 9590, "won": 6000}, {"open": 0, "weighted": 0, "won": 0}]);
});
test("Stage 3: Follow-ups depend on the date", () => {
  same([followUps(DEALS, '2026-06-15'), followUps(DEALS, '2026-05-01').length, daysBetween('2026-02-27', '2026-03-01')], [[{"id": "d5", "title": "Support plan", "daysSince": 48}, {"id": "d2", "title": "Online ordering", "daysSince": 26}, {"id": "d3", "title": "Booking system", "daysSince": 14}], 0, 2]);
});
test("Stage 3: Search", () => {
  same([searchDeals(DEALS, CONTACTS, 'northwind'), searchDeals(DEALS, CONTACTS, 'PRIYA'), searchDeals(DEALS, CONTACTS, ' ').length, searchDeals(DEALS, CONTACTS, 'zzz')], [["d1", "d5"], ["d3"], 6, []]);
});
