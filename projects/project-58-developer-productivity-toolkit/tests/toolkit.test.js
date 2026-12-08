// Run with: node --test   (Node 18+, no dependencies). Generated from the stage logic tests.
const test = require("node:test");
const assert = require("node:assert/strict");
const path = require("node:path");
const lib = Object.assign({}, require(path.join(__dirname, "../solution/toolkit.js")));
const { convertCase, createRegistry, decodeShare, encodeShare, findMatches, formatJson, fromBase64, lineDiff, parsePipeline, registry, runPipeline, splitWords, toBase64 } = lib;
// JSON round-trip compares plain data the way the website's tests do (and treats -0 as 0).
const same = (actual, expected) => assert.deepStrictEqual(actual === undefined ? undefined : JSON.parse(JSON.stringify(actual)), expected);

test("Stage 1: The registry", () => {
  same((() => { const r = createRegistry(); const msg = (f) => { try { f(); return 'ok'; } catch (e) { return e.message; } }; r.register({ id: 'upper', name: 'Upper', description: 'Upper case', run: (i) => ({ output: i.toUpperCase() }) }); r.register({ id: 'boom', name: 'Boom', run: () => { throw new Error('Exploded.'); } }); return [msg(() => r.register({ id: 'Bad Id', run() {} })), msg(() => r.register({ id: 'upper', run() {} })), msg(() => r.register({ id: 'x' })), r.list().map((t) => t.id), r.run('upper', 'hi'), r.run('boom', 'x'), r.run('nope', 'x')]; })(), ["A tool needs an id like 'json' or 'line-diff'.", "A tool called \"upper\" is already registered.", "Tool \"x\" needs a run function.", ["upper", "boom"], {"ok": true, "output": "HI", "info": ""}, {"ok": false, "error": "Exploded."}, {"ok": false, "error": "No tool called \"nope\"."}]);
});
test("Stage 1: Case conversion", () => {
  same((() => { let err = ''; try { convertCase('a', 'sponge'); } catch (e) { err = e.message; } return [splitWords('parseHTTPResponse v2-final_copy'), ['camel', 'pascal', 'snake', 'kebab', 'constant', 'title'].map((s) => convertCase('Hello world from the toolkit', s)), err]; })(), [["parse", "http", "response", "v2", "final", "copy"], ["helloWorldFromTheToolkit", "HelloWorldFromTheToolkit", "hello_world_from_the_toolkit", "hello-world-from-the-toolkit", "HELLO_WORLD_FROM_THE_TOOLKIT", "Hello World From The Toolkit"], "Unknown style \"sponge\"."]);
});
test("Stage 1: Base64 with UTF-8", () => {
  same((() => { const msg = (f) => { try { return f(); } catch (e) { return e.message; } }; return [toBase64('Hello'), toBase64('héllo'), fromBase64('aMOpbGxv'), fromBase64(' SGVs\nbG8= '), msg(() => fromBase64('abc')), msg(() => fromBase64('/w==')), fromBase64(toBase64('✓ done'))]; })(), ["SGVsbG8=", "aMOpbGxv", "héllo", "Hello", "Not valid Base64.", "The decoded bytes are not UTF-8 text.", "✓ done"]);
});
test("Stage 2: JSON formatting", () => {
  same((() => { let err = ''; try { formatJson('{"a": 1,}'); } catch (e) { err = e.message; } return [formatJson('{"b":1,"a":[1,2]}'), formatJson('{ "b": 1, "a": { "d": 1, "c": 2 } }', 'sort').output, formatJson(' [1, 2, 3] ', 'minify'), formatJson('"hi"').info, err]; })(), [{"output": "{\n  \"b\": 1,\n  \"a\": [\n    1,\n    2\n  ]\n}", "info": "Object with 2 keys"}, "{\n  \"a\": {\n    \"c\": 2,\n    \"d\": 1\n  },\n  \"b\": 1\n}", {"output": "[1,2,3]", "info": "Array with 3 items"}, "string", "Invalid JSON: check quotes, commas and brackets."]);
});
test("Stage 2: Regex matches", () => {
  same((() => { const msg = (f) => { try { return f(); } catch (e) { return e.message; } }; return [findMatches('ada@example.com, ben@example.org', '(\\w+)@example\\.(\\w+)'), findMatches('A a', 'a', 'i').length, msg(() => findMatches('x', '(')), msg(() => findMatches('x', ''))]; })(), [[{"match": "ada@example.com", "index": 0, "groups": ["ada", "com"]}, {"match": "ben@example.org", "index": 17, "groups": ["ben", "org"]}], 2, "Invalid regular expression.", "Enter a pattern."]);
});
test("Stage 2: Line diff", () => {
  same([lineDiff('a\nb\nc', 'a\nc\nd').map((l) => l.type + l.text), lineDiff('same', 'same').length], [[" a", "-b", " c", "+d"], 1]);
});
test("Stage 3: Pipelines", () => {
  same([parsePipeline(' case:kebab > base64 '), runPipeline(registry, 'case:kebab > base64:encode', 'parseHTTPResponse'), runPipeline(registry, 'base64:decode > case:snake', 'not base64!').steps], [[{"tool": "case", "option": "kebab"}, {"tool": "base64", "option": ""}], {"ok": true, "output": "cGFyc2UtaHR0cC1yZXNwb25zZQ==", "steps": [{"tool": "case", "ok": true, "output": "parse-http-response"}, {"tool": "base64", "ok": true, "output": "cGFyc2UtaHR0cC1yZXNwb25zZQ=="}]}, [{"tool": "base64", "ok": false, "error": "Not valid Base64."}]]);
});
test("Stage 3: Share codes", () => {
  same((() => { const msg = (f) => { try { return f(); } catch (e) { return e.message; } }; const code = encodeShare('case', 'héllo world', { style: 'snake' }); return [decodeShare(code, registry), msg(() => decodeShare('nonsense', registry)), msg(() => decodeShare(encodeShare('nope', '', {}), registry)), msg(() => decodeShare(toBase64('[1]'), registry))]; })(), [{"tool": "case", "input": "héllo world", "options": {"style": "snake"}}, "This share code is not valid.", "This share code is not valid.", "This share code is not valid."]);
});
