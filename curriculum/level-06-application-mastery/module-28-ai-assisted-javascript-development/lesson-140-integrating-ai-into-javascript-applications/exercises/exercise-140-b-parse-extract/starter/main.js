// parseExtraction(reply) parses a JSON string expected to look like { emails: string[], numbers: number[] }.
// Return { ok: true, emails, numbers } when valid.
// Return { ok: false, error: "not JSON" } if JSON.parse fails,
//        { ok: false, error: "wrong shape" } if emails or numbers is not an array of the right type.
console.log(parseExtraction('{"emails":["ada@example.com"],"numbers":[3,12.5]}'));
console.log(parseExtraction("Sure! Here is the JSON you asked for"));
console.log(parseExtraction('{"emails":"ada@example.com","numbers":[]}'));
