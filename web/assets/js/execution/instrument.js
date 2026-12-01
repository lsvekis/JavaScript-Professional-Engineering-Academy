/*
 * JSPAInstrument: parses learner code with Acorn (vendored, MIT) and rewrites it before execution.
 *  - Reports syntax errors with line and column, before anything runs.
 *  - Adds loop guards so an infinite loop stops with a clear message instead of freezing a page.
 *  - Optionally adds tracing calls used by the Execution Visualizer: a step before each statement
 *    with the variables visible at that point, and call-stack enter/exit for ordinary functions.
 * The visualizer therefore shows instrumented execution of the learner's real code. It is a model,
 * not the JavaScript engine's internal debugger. Async functions and generators are run but are not
 * pushed onto the visual call stack, because a simple enter/exit model would be misleading for them.
 */
(function (root) {
  "use strict";
  const acorn = root.acorn || (typeof require === "function" ? require("acorn") : null);
  const PARSE = { ecmaVersion: "latest", sourceType: "script", locations: true, allowAwaitOutsideFunction: true, allowReturnOutsideFunction: true, preserveParens: true };

  function parse(code) {
    try { return { ok: true, ast: acorn.parse(code, PARSE) }; }
    catch (e) {
      const loc = e.loc || {};
      return { ok: false, error: { name: "SyntaxError", message: String(e.message).replace(/\s*\(\d+:\d+\)$/, ""), line: loc.line || null, col: loc.column != null ? loc.column + 1 : null, phase: "syntax" } };
    }
  }

  function children(node) {
    const out = [];
    for (const key of Object.keys(node)) {
      if (key === "loc" || key === "start" || key === "end" || key === "type") continue;
      const v = node[key];
      if (Array.isArray(v)) v.forEach((c) => { if (c && typeof c.type === "string") out.push(c); });
      else if (v && typeof v.type === "string") out.push(v);
    }
    return out;
  }

  function patternNames(p, acc) {
    if (!p) return acc;
    switch (p.type) {
      case "Identifier": acc.push(p.name); break;
      case "ObjectPattern": p.properties.forEach((pr) => patternNames(pr.type === "RestElement" ? pr.argument : pr.value, acc)); break;
      case "ArrayPattern": p.elements.forEach((el) => patternNames(el, acc)); break;
      case "RestElement": patternNames(p.argument, acc); break;
      case "AssignmentPattern": patternNames(p.left, acc); break;
    }
    return acc;
  }

  const LOOPS = new Set(["ForStatement", "ForInStatement", "ForOfStatement", "WhileStatement", "DoWhileStatement"]);
  const FUNCS = new Set(["FunctionDeclaration", "FunctionExpression", "ArrowFunctionExpression"]);

  function prepare(code, opts) {
    opts = opts || {};
    const p = parse(code);
    if (!p.ok) return p;
    const ins = []; // {pos, text, pri}
    const add = (pos, text, pri) => ins.push({ pos, text, pri: pri || 0 });
    const guard = (line) => "if(++__jspa.loops>__jspa.maxLoops)__jspa.loopLimit(" + line + ");";
    const trace = !!opts.trace;

    // scope stack for tracing: each entry { name, names:Set }
    const scopes = [];
    function snapshot() {
      // Only names declared so far are listed, innermost scope last.
      return "()=>[" + scopes.map((s) => "{n:" + JSON.stringify(s.name) + ",v:{" + [...s.names].filter((n) => n !== "arguments" && !n.startsWith("__jspa")).map((n) => "get " + JSON.stringify(n) + "(){return " + n + "}").join(",") + "}}").join(",") + "]";
    }
    function hoistDeclarations(stmts, scope, includeVar) {
      for (const st of stmts) {
        if (st.type === "FunctionDeclaration" && st.id) scope.names.add(st.id.name);
        if (st.type === "ClassDeclaration" && st.id) scope.names.add(st.id.name);
        if (st.type === "VariableDeclaration") st.declarations.forEach((d) => patternNames(d.id, []).forEach((n) => scope.names.add(n)));
      }
      if (includeVar) collectVars(stmts, scope);
    }
    function collectVars(nodes, scope) {
      // var declarations are function scoped: collect them from nested blocks but not nested functions
      const visit = (n) => {
        if (!n || FUNCS.has(n.type)) return;
        if (n.type === "VariableDeclaration" && n.kind === "var") n.declarations.forEach((d) => patternNames(d.id, []).forEach((x) => scope.names.add(x)));
        children(n).forEach(visit);
      };
      nodes.forEach(visit);
    }
    function stepAt(stmt) { if (trace && stmt.type !== "FunctionDeclaration" && stmt.type !== "EmptyStatement") add(stmt.start, "__jspa.step(" + stmt.loc.start.line + "," + snapshot() + ");", 1); }

    function walkList(stmts) { stmts.forEach((s) => { stepAt(s); walk(s); }); }

    function walk(node) {
      if (!node) return;
      if (node.type === "Program") {
        const sc = { name: "Global", names: new Set() }; scopes.push(sc);
        hoistDeclarations(node.body, sc, true); walkList(node.body); scopes.pop(); return;
      }
      if (node.type === "BlockStatement") {
        const sc = { name: "Block", names: new Set() };
        hoistDeclarations(node.body.filter((s) => s.type !== "VariableDeclaration" || s.kind !== "var"), sc, false);
        const pushed = sc.names.size > 0; if (pushed) scopes.push(sc);
        walkList(node.body); if (pushed) scopes.pop(); return;
      }
      if (node.type === "SwitchCase") { if (node.test) walk(node.test); walkList(node.consequent); return; }
      if (LOOPS.has(node.type)) {
        const line = node.loc.start.line;
        let sc = null;
        if ((node.type === "ForStatement" && node.init && node.init.type === "VariableDeclaration" && node.init.kind !== "var") ||
            ((node.type === "ForInStatement" || node.type === "ForOfStatement") && node.left.type === "VariableDeclaration" && node.left.kind !== "var")) {
          const decl = node.type === "ForStatement" ? node.init : node.left;
          sc = { name: "Loop", names: new Set() }; decl.declarations.forEach((d) => patternNames(d.id, []).forEach((n) => sc.names.add(n))); scopes.push(sc);
        }
        ["init", "test", "update", "left", "right"].forEach((k) => node[k] && walk(node[k]));
        const body = node.body;
        if (body.type === "BlockStatement") { add(body.start + 1, guard(line), 5); walk(body); }
        else {
          add(body.start, "{" + guard(line) + (trace ? "__jspa.step(" + body.loc.start.line + "," + snapshot() + ");" : ""), 5);
          walk(body); add(body.end, "}", -5);
        }
        if (sc) scopes.pop();
        return;
      }
      if (node.type === "VariableDeclarator" && node.init && FUNCS.has(node.init.type) && !node.init.id && node.id.type === "Identifier") node.init.jspaName = node.id.name;
      if ((node.type === "Property" || node.type === "MethodDefinition") && node.value && FUNCS.has(node.value.type) && node.key && node.key.type === "Identifier") node.value.jspaName = node.key.name;
      if (FUNCS.has(node.type)) {
        const name = node.id ? node.id.name : node.jspaName ? node.jspaName : (node.type === "ArrowFunctionExpression" ? "arrow function" : "anonymous function");
        const sc = { name: name + "()", names: new Set() };
        node.params.forEach((pp) => patternNames(pp, []).forEach((n) => sc.names.add(n)));
        node.params.forEach(walk);
        const track = trace && !node.async && !node.generator;
        const line = node.loc.start.line;
        scopes.push(sc);
        if (node.body.type === "BlockStatement") {
          hoistDeclarations(node.body.body, sc, true);
          if (track) { add(node.body.start + 1, "__jspa.enter(" + JSON.stringify(name) + "," + line + ");try{", 6); add(node.body.end - 1, "}finally{__jspa.exit()}", -6); }
          walkList(node.body.body);
        } else {
          if (track) { add(node.body.start, "{__jspa.enter(" + JSON.stringify(name) + "," + line + ");try{" + "__jspa.step(" + node.body.loc.start.line + "," + snapshot() + ");return (", 6); add(node.body.end, ")}finally{__jspa.exit()}}", -6); }
          walk(node.body);
        }
        scopes.pop();
        return;
      }
      if (node.type === "ClassDeclaration" || node.type === "ClassExpression") { if (node.superClass) walk(node.superClass); node.body.body.forEach((m) => { if (m.computed) walk(m.key); if (m.value) { if (FUNCS.has(m.value.type) && m.key && m.key.type === "Identifier") m.value.jspaName = (node.id ? node.id.name + "." : "") + m.key.name; walk(m.value); } if (m.type === "StaticBlock") walkList(m.body); }); return; }
      if (node.type === "CatchClause") {
        const sc = { name: "catch", names: new Set(patternNames(node.param, [])) }; scopes.push(sc); walk(node.body); scopes.pop(); return;
      }
      children(node).forEach(walk);
    }
    walk(p.ast);
    // apply insertions from the end; at equal positions higher priority goes first in the text
    ins.sort((a, b) => b.pos - a.pos || a.pri - b.pri);
    let out = code;
    for (const i of ins) out = out.slice(0, i.pos) + i.text + out.slice(i.pos);
    return { ok: true, code: out, lineCount: code.split("\n").length };
  }

  const api = { parse, prepare };
  root.JSPAInstrument = api;
  if (typeof module !== "undefined" && module.exports) module.exports = api;
})(typeof globalThis !== "undefined" ? globalThis : this);
