"""Module 20 · Advanced Browser Capabilities (Lessons 96–100). Browser examples run in the sandboxed preview page."""
from authoring import write_lesson, write_debug
from module_02 import Q, EX
from lv2 import PR
from lv3 import DEX

CANVAS = '<canvas id="c" width="200" height="120"></canvas>'
CANVAS_CSS = "canvas { border: 1px solid #94a3b8; background: #fff; }"
WORKER_NOTE = "Each worker here is built from a Blob URL, so the whole example fits in one file. In a real project you would usually write new Worker(\"worker.js\", { type: \"module\" })."

# ------------------------------------------------------------------ Lesson 96
L96 = {
 "number": 96,
 "openingQuestion": "Charts, games and photo editors draw thousands of shapes and pixels. HTML elements would be far too slow for that. What do they draw on instead?",
 "objective": "Draw with the Canvas 2D API: coordinates, shapes, paths, text and pixels; animate with requestAnimationFrame; and map mouse positions to canvas coordinates.",
 "prerequisites": ["lesson-055", "lesson-080"], "estimatedMinutes": 55, "skills": ["canvas", "graphics"],
 "starter": {"code": "const canvas = document.querySelector(\"#c\");\nconst ctx = canvas.getContext(\"2d\");\nctx.fillStyle = \"#2563eb\";\nctx.fillRect(20, 20, 80, 50);\nctx.strokeStyle = \"#dc2626\";\nctx.lineWidth = 4;\nctx.beginPath();\nctx.arc(150, 60, 30, 0, Math.PI * 2);\nctx.stroke();\nconsole.log(canvas.width + \"x\" + canvas.height);\n",
  "html": CANVAS, "css": CANVAS_CSS, "note": "The preview shows the canvas. (0, 0) is the top-left corner; y grows downwards."},
 "beginner": [
  "A `<canvas>` element is a grid of pixels you draw on with JavaScript. `canvas.getContext(\"2d\")` gives you a **context** object with the drawing methods.",
  "Coordinates start at the **top-left** corner (0, 0). x grows to the right and **y grows downwards**.",
  "Rectangles are drawn directly (`fillRect`, `strokeRect`). Other shapes use a **path**: `beginPath()`, then `moveTo`, `lineTo` or `arc`, then `fill()` or `stroke()`.",
  "Canvas does not remember shapes. To change the picture you clear it (`clearRect`) and draw everything again."
 ],
 "professional": [
  "`width` and `height` attributes set the drawing resolution; CSS only stretches the element. For sharp drawing on high-density screens, multiply the size by `devicePixelRatio` and scale the context.",
  "Animate with `requestAnimationFrame(callback)`: the browser calls you before the next repaint (usually 60 times a second) and pauses in hidden tabs. Move things by elapsed time, not by frame count.",
  "Mouse events give page coordinates. Subtract `canvas.getBoundingClientRect()` (and scale if CSS resizes the canvas) to get canvas coordinates for hit testing.",
  "`getImageData` and `putImageData` read and write raw RGBA pixels (4 bytes per pixel), the basis of image filters. Canvas content is not accessible to screen readers, so provide a text alternative."
 ],
 "definitions": [
  {"term": "Canvas", "definition": "An HTML element that provides a bitmap surface for drawing with JavaScript."},
  {"term": "Rendering context", "definition": "The object returned by getContext that holds the drawing methods and current styles."},
  {"term": "Path", "definition": "A series of lines and curves built with beginPath, moveTo, lineTo and arc, then filled or stroked."},
  {"term": "requestAnimationFrame", "definition": "A browser function that runs a callback before the next repaint, used for smooth animation."},
  {"term": "ImageData", "definition": "An object holding the RGBA values of a rectangle of canvas pixels."}
 ],
 "visual": {"object": "object-076", "title": "Canvas coordinate explorer", "caption": "Move the pointer over a canvas and see page, element and canvas coordinates side by side."},
 "examples": [
  DEX("shapes", "Shapes, paths and text", "Rectangles directly, everything else through paths.", CANVAS, """
    const ctx = document.querySelector("#c").getContext("2d");
    ctx.fillStyle = "#e0f2fe";
    ctx.fillRect(0, 0, 200, 120);
    ctx.fillStyle = "#16a34a";
    ctx.beginPath();
    ctx.moveTo(30, 100);
    ctx.lineTo(70, 30);
    ctx.lineTo(110, 100);
    ctx.closePath();
    ctx.fill();
    ctx.fillStyle = "#1e293b";
    ctx.font = "16px sans-serif";
    ctx.fillText("Peak", 120, 60);
    const [r, g, b] = ctx.getImageData(70, 80, 1, 1).data;
    console.log("pixel inside the triangle:", r, g, b);
    console.log("text width:", Math.round(ctx.measureText("Peak").width) > 0);
   """, ["pixel inside the triangle: 22 163 74", "text width: true"], ["Forgetting beginPath(), so every new shape redraws all the earlier lines too."], "Draw a sun with arc().", ["fillRect", "paths", "fillText"], "canvas", "drawing app", css=CANVAS_CSS, api="Canvas 2D"),
  DEX("bar-chart", "A bar chart from data", "Scale data values to pixel heights and draw from the bottom up.", CANVAS, """
    const canvas = document.querySelector("#c");
    const ctx = canvas.getContext("2d");
    const temps = [{ city: "Toronto", c: 4 }, { city: "Lisbon", c: 19 }, { city: "Oslo", c: 1 }];
    const max = Math.max(...temps.map((t) => t.c));
    const barWidth = 40, gap = 20, bottom = canvas.height - 20;
    temps.forEach((t, i) => {
      const height = Math.round((t.c / max) * 80);
      const x = gap + i * (barWidth + gap);
      ctx.fillStyle = "#2563eb";
      ctx.fillRect(x, bottom - height, barWidth, height);
      ctx.fillStyle = "#111827";
      ctx.font = "11px sans-serif";
      ctx.fillText(t.city, x, bottom + 14);
      console.log(t.city + ": x=" + x + " height=" + height);
    });
   """, ["Toronto: x=20 height=17", "Lisbon: x=80 height=80", "Oslo: x=140 height=4"], ["Drawing bars from y=0, which makes them hang from the top."], "Label each bar with its value.", ["scaling", "data visualization"], "canvas", "weather dashboard", difficulty="intermediate", css=CANVAS_CSS, api="Canvas 2D"),
  DEX("animate", "Animation with requestAnimationFrame", "Clear, update and draw each frame; move by elapsed time.", CANVAS, """
    const canvas = document.querySelector("#c");
    const ctx = canvas.getContext("2d");
    const ball = { x: 20, y: 60, speed: 120 };
    let last = null, frames = 0;
    await new Promise((done) => {
      function frame(time) {
        if (last !== null) ball.x += ball.speed * (time - last) / 1000;
        last = time;
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        ctx.beginPath();
        ctx.arc(ball.x, ball.y, 10, 0, Math.PI * 2);
        ctx.fillStyle = "#f97316";
        ctx.fill();
        frames++;
        if (frames < 10) requestAnimationFrame(frame); else done();
      }
      requestAnimationFrame(frame);
    });
    console.log("frames drawn:", frames);
    console.log("ball moved right:", ball.x > 20);
   """, ["frames drawn: 10", "ball moved right: true"], ["Moving a fixed number of pixels per frame, so the speed depends on the screen's refresh rate."], "Make the ball bounce off the right edge.", ["requestAnimationFrame", "game loop"], "canvas", "canvas game", difficulty="intermediate", css=CANVAS_CSS, api="requestAnimationFrame"),
  DEX("hit-test", "Clicks in canvas coordinates", "Convert the event position with getBoundingClientRect, then test each shape.", CANVAS, """
    const canvas = document.querySelector("#c");
    const ctx = canvas.getContext("2d");
    const targets = [{ name: "blue", x: 20, y: 20, w: 60, h: 40 }, { name: "red", x: 110, y: 50, w: 60, h: 40 }];
    for (const t of targets) { ctx.fillStyle = t.name; ctx.fillRect(t.x, t.y, t.w, t.h); }
    function toCanvas(event) {
      const rect = canvas.getBoundingClientRect();
      // subtract the border (clientLeft/clientTop) and scale in case CSS resizes the canvas
      const x = (event.clientX - rect.left - canvas.clientLeft) * (canvas.width / canvas.clientWidth);
      const y = (event.clientY - rect.top - canvas.clientTop) * (canvas.height / canvas.clientHeight);
      return { x, y };
    }
    canvas.addEventListener("click", (event) => {
      const p = toCanvas(event);
      const hit = targets.find((t) => p.x >= t.x && p.x <= t.x + t.w && p.y >= t.y && p.y <= t.y + t.h);
      console.log("click at", Math.round(p.x), Math.round(p.y), "->", hit ? hit.name : "nothing");
    });
    const rect = canvas.getBoundingClientRect();
    for (const [x, y] of [[30, 30], [150, 70], [100, 10]]) {
      canvas.dispatchEvent(new MouseEvent("click", { clientX: rect.left + canvas.clientLeft + x, clientY: rect.top + canvas.clientTop + y }));
    }
   """, ["click at 30 30 -> blue", "click at 150 70 -> red", "click at 100 10 -> nothing"], ["Using event.clientX directly as a canvas coordinate."], "Highlight the shape that was clicked.", ["hit testing", "coordinates"], "canvas", "canvas game", difficulty="advanced", css=CANVAS_CSS, api="Canvas 2D")
 ],
 "exercises": [
  {"type": "A", "slug": "missing-begin-path", "title": "Every circle turns red", "objective": "Start a new path for each shape.", "env": "dom",
   "html": CANVAS, "css": CANVAS_CSS,
   "starter": """
    const ctx = document.querySelector("#c").getContext("2d");
    const dots = [{ x: 40, color: "#2563eb" }, { x: 100, color: "#16a34a" }, { x: 160, color: "#dc2626" }];
    for (const d of dots) {
      ctx.arc(d.x, 60, 15, 0, Math.PI * 2);
      ctx.fillStyle = d.color;
      ctx.fill();
    }
    const colorAt = (x) => Array.from(ctx.getImageData(x, 60, 1, 1).data.slice(0, 3)).join(",");
    console.log(colorAt(40), "|", colorAt(160));
   """,
   "prediction": {"question": "What colour is the first dot at the end?", "options": ["Blue", "Red", "Green", "Transparent"], "answer": 1, "explanation": "Without beginPath the path keeps growing, so the last fill paints all the circles red."},
   "instructions": ["Predict, then run.", "Start a new path for each dot so every dot keeps its own colour.", "Press **Run Tests**."],
   "sampleInput": "three dots", "expectedOutput": "37,99,235 | 220,38,38",
   "hints": ["Look at the preview: are the colours right?", "One path is reused for every circle.", "Call ctx.beginPath() at the start of each loop iteration."],
   "solution": """
    const ctx = document.querySelector("#c").getContext("2d");
    const dots = [{ x: 40, color: "#2563eb" }, { x: 100, color: "#16a34a" }, { x: 160, color: "#dc2626" }];
    for (const d of dots) {
      ctx.beginPath();
      ctx.arc(d.x, 60, 15, 0, Math.PI * 2);
      ctx.fillStyle = d.color;
      ctx.fill();
    }
    const colorAt = (x) => Array.from(ctx.getImageData(x, 60, 1, 1).data.slice(0, 3)).join(",");
    console.log(colorAt(40), "|", colorAt(160));
   """,
   "tests": [{"name": "Each dot keeps its colour", "kind": "output", "expect": ["37,99,235 | 220,38,38"]}, {"name": "Green in the middle", "kind": "value", "expr": "colorAt(100)", "expect": "22,163,74"}]},
  {"type": "B", "slug": "grid", "title": "Draw a grid", "objective": "Use loops and coordinates to draw lines.", "env": "dom",
   "html": CANVAS, "css": CANVAS_CSS,
   "starter": """
    const canvas = document.querySelector("#c");
    const ctx = canvas.getContext("2d");
    // drawGrid(ctx, size) draws vertical and horizontal lines every `size` pixels (starting at size, not 0)
    // in colour "#000000" with lineWidth 1, and returns { vertical, horizontal } line counts.
    console.log(drawGrid(ctx, 40));
   """,
   "instructions": ["Write `drawGrid(ctx, size)` using `ctx.canvas.width` and `ctx.canvas.height`.", "Draw each line on a half pixel (`x + 0.5`) so it is crisp, and count the lines.", "Press **Run Tests**."],
   "sampleInput": "size 40 on 200x120", "expectedOutput": "{vertical: 4, horizontal: 2}",
   "hints": ["for (let x = size; x < width; x += size) { ... }", "ctx.beginPath(); ctx.moveTo(x + 0.5, 0); ctx.lineTo(x + 0.5, height); ctx.stroke();", "Count lines in two variables and return them."],
   "solution": """
    const canvas = document.querySelector("#c");
    const ctx = canvas.getContext("2d");
    function drawGrid(ctx, size) {
      const { width, height } = ctx.canvas;
      ctx.strokeStyle = "#000000";
      ctx.lineWidth = 1;
      let vertical = 0, horizontal = 0;
      for (let x = size; x < width; x += size) {
        ctx.beginPath(); ctx.moveTo(x + 0.5, 0); ctx.lineTo(x + 0.5, height); ctx.stroke();
        vertical++;
      }
      for (let y = size; y < height; y += size) {
        ctx.beginPath(); ctx.moveTo(0, y + 0.5); ctx.lineTo(width, y + 0.5); ctx.stroke();
        horizontal++;
      }
      return { vertical, horizontal };
    }
    console.log(drawGrid(ctx, 40));
   """,
   "tests": [{"name": "Counts the lines", "kind": "output", "expect": ["{vertical: 4, horizontal: 2}"]}, {"name": "A line is drawn at x = 40", "kind": "value", "expr": "ctx.getImageData(40, 10, 1, 1).data[3] > 0", "expect": True}, {"name": "No line at x = 20", "kind": "value", "expr": "ctx.getImageData(20, 10, 1, 1).data[3]", "expect": 0}]},
  {"type": "C", "slug": "line-chart", "title": "A line chart with points", "objective": "Scale data into canvas coordinates and draw a chart.", "env": "dom",
   "html": CANVAS, "css": CANVAS_CSS,
   "starter": """
    const canvas = document.querySelector("#c");
    const ctx = canvas.getContext("2d");
    const values = [3, 8, 5, 10, 6];
    // toPoints(values, width, height, padding) returns [{x, y}] where:
    //   x spreads evenly from padding to width - padding
    //   y maps 0 to height - padding and the max value to padding (higher values are higher on screen)
    // Draw a line through the points and a small circle at each. Print the points.
   """,
   "instructions": ["Write `toPoints` (pure: no drawing) and a `drawChart(ctx, points)` function.", "Use `padding = 10` on the 200x120 canvas and round x and y to whole numbers.", "Print the points with `console.log(points.map((p) => p.x + \",\" + p.y).join(\" \"))`. Press **Run Tests**."],
   "sampleInput": "[3, 8, 5, 10, 6]", "expectedOutput": "10,80 55,30 100,60 145,10 190,50",
   "hints": ["step = (width - 2 * padding) / (values.length - 1)", "y = height - padding - (v / max) * (height - 2 * padding)", "moveTo the first point, lineTo the rest, stroke; then an arc per point."],
   "solution": """
    const canvas = document.querySelector("#c");
    const ctx = canvas.getContext("2d");
    const values = [3, 8, 5, 10, 6];
    function toPoints(values, width, height, padding) {
      const max = Math.max(...values);
      const step = (width - 2 * padding) / (values.length - 1);
      return values.map((v, i) => ({ x: Math.round(padding + i * step), y: Math.round(height - padding - (v / max) * (height - 2 * padding)) }));
    }
    function drawChart(ctx, points) {
      ctx.strokeStyle = "#2563eb";
      ctx.lineWidth = 2;
      ctx.beginPath();
      points.forEach((p, i) => (i === 0 ? ctx.moveTo(p.x, p.y) : ctx.lineTo(p.x, p.y)));
      ctx.stroke();
      ctx.fillStyle = "#1e3a8a";
      for (const p of points) { ctx.beginPath(); ctx.arc(p.x, p.y, 3, 0, Math.PI * 2); ctx.fill(); }
    }
    const points = toPoints(values, canvas.width, canvas.height, 10);
    drawChart(ctx, points);
    console.log(points.map((p) => p.x + "," + p.y).join(" "));
   """,
   "tests": [{"name": "Prints the points", "kind": "output", "expect": ["10,80 55,30 100,60 145,10 190,50"]}, {"name": "toPoints is pure", "kind": "value", "expr": "toPoints([0, 5], 100, 60, 0)", "expect": [{"x": 0, "y": 60}, {"x": 100, "y": 0}]}, {"name": "Something is drawn at the highest point", "kind": "value", "expr": "ctx.getImageData(145, 10, 1, 1).data[3] > 0", "expect": True}]}
 ],
 "prediction": {"code": "// canvas is 200 wide and 100 high\nctx.fillRect(0, 90, 200, 10);\n", "question": "Where does the rectangle appear?", "options": ["Along the top edge", "Along the bottom edge", "Down the left side", "In the centre"], "answer": 1, "explanation": "y grows downwards, so y = 90 to 100 is the bottom strip."},
 "debugging": "debug-096",
 "scenario": {"title": "A live sales chart", "text": "A dashboard shows sales for the last hour as a line chart that updates every few seconds. Canvas keeps it fast: on each update the chart scales the new values to pixels, clears the canvas and redraws, and a hidden table provides the same numbers for screen readers.", "code": "const scaleY = (v, max, h) => h - (v / max) * h;\nconsole.log(scaleY(50, 100, 120));\n"},
 "quiz": [
  Q("q-096-1", "Concept", "Where is (0, 0) on a canvas?", ["Centre", "Bottom-left", "Top-left", "Bottom-right"], 2, ["No.", "That is maths graphs.", "Correct.", "No."]),
  Q("q-096-2", "Concept", "How do you change a shape already drawn on a canvas?", ["Edit its properties", "Clear and redraw", "Use the DOM", "Call ctx.update()"], 1, ["Canvas keeps no shapes.", "Correct.", "Shapes are pixels.", "No such method."]),
  Q("q-096-3", "Identify the bug", "Why do all circles take the last colour?", ["arc is wrong", "beginPath is never called", "fillStyle is ignored", "The canvas is too small"], 1, ["It works.", "Correct.", "It is used for the last fill.", "Unrelated."], "for (const d of dots) { ctx.arc(d.x, 50, 10, 0, 7); ctx.fillStyle = d.color; ctx.fill(); }"),
  Q("q-096-4", "Concept", "Why use requestAnimationFrame instead of setInterval for animation?", ["It is shorter", "It syncs with repaints and pauses in hidden tabs", "It runs faster than the screen", "It is required"], 1, ["Not the point.", "Correct.", "It matches the display.", "setInterval works but worse."]),
  Q("q-096-5", "Predict the output", "How many bytes does getImageData return for a 2x2 area?", ["4", "8", "16", "32"], 2, ["Per pixel.", "No.", "Correct: 4 pixels x RGBA.", "No."], "ctx.getImageData(0, 0, 2, 2).data.length"),
  Q("q-096-6", "Compare two solutions", "Which keeps the speed constant on 60 Hz and 120 Hz screens?", ["x += 2 each frame", "x += speed * elapsedSeconds", "Both", "Neither"], 1, ["Twice as fast at 120 Hz.", "Correct.", "Only one.", "One does."])
 ],
 "summary": ["Canvas is a pixel surface drawn with a 2D context.", "y grows downwards from the top-left corner.", "Use paths for shapes and redraw everything each frame.", "Animate with requestAnimationFrame and elapsed time."],
 "relatedProject": "project-36", "next": "lesson-097",
 "prompts": PR("the Canvas 2D API", "Explain canvas coordinates, paths and redrawing using a whiteboard as the analogy.", "Give me five canvas drawing snippets and ask what appears.", "My canvas animation runs at different speeds on different screens.", "Create three exercises on shapes, charts and hit testing.", "Review my canvas code for missing beginPath calls and frame-rate-dependent movement.")
}
D96 = {"id": "debug-096", "slug": "canvas-trails", "lesson": "lesson-096", "level": 4, "category": "Canvas", "title": "The moving box leaves a trail", "env": "dom",
 "html": CANVAS, "css": CANVAS_CSS,
 "problem": "A box should move across the canvas, but every old position stays visible, leaving a smear.",
 "reproduce": ["Press **Run Code** and look at the preview.", "Check the pixel where the box started.", "Look at what each frame does before drawing."],
 "expected": "start pixel cleared: true", "actual": "start pixel cleared: false",
 "broken": """
  const canvas = document.querySelector("#c");
  const ctx = canvas.getContext("2d");
  let x = 10;
  await new Promise((done) => {
    function frame() {
      ctx.fillStyle = "#7c3aed";
      ctx.fillRect(x, 50, 20, 20);
      x += 15;
      if (x < 160) requestAnimationFrame(frame); else done();
    }
    requestAnimationFrame(frame);
  });
  console.log("start pixel cleared: " + (ctx.getImageData(15, 55, 1, 1).data[3] === 0));
 """,
 "fixed": """
  const canvas = document.querySelector("#c");
  const ctx = canvas.getContext("2d");
  let x = 10;
  await new Promise((done) => {
    function frame() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "#7c3aed";
      ctx.fillRect(x, 50, 20, 20);
      x += 15;
      if (x < 160) requestAnimationFrame(frame); else done();
    }
    requestAnimationFrame(frame);
  });
  console.log("start pixel cleared: " + (ctx.getImageData(15, 55, 1, 1).data[3] === 0));
 """,
 "hints": ["Canvas keeps every pixel you draw.", "Nothing removes the previous frame.", "Call ctx.clearRect(0, 0, canvas.width, canvas.height) at the start of each frame."],
 "tests": [{"name": "Old frames are cleared", "kind": "output", "expect": ["start pixel cleared: true"]}],
 "rootCause": "Each frame drew the box at its new position without clearing the canvas, so all earlier frames stayed on screen.",
 "prevention": ["Clear (or repaint the background) at the start of every frame.", "Structure animations as clear, update, draw.", "Check the preview while developing animations."]}

# ------------------------------------------------------------------ Lesson 97
L97 = {
 "number": 97,
 "openingQuestion": "A button starts a heavy calculation and the whole page freezes: no scrolling, no typing. How can JavaScript work hard without blocking the page?",
 "objective": "Run heavy work in Web Workers: create workers, exchange messages, wrap them in promises, handle errors, and understand structured cloning and transfer.",
 "prerequisites": ["lesson-080", "lesson-078"], "estimatedMinutes": 50, "skills": ["web-workers", "performance"],
 "starter": {"code": "const source = \"onmessage = (e) => { let sum = 0; for (let i = 1; i <= e.data; i++) sum += i; postMessage(sum); };\";\nconst worker = new Worker(URL.createObjectURL(new Blob([source], { type: \"text/javascript\" })));\nconst result = await new Promise((resolve) => {\n  worker.onmessage = (e) => resolve(e.data);\n  worker.postMessage(1000000);\n});\nconsole.log(\"sum:\", result);\nworker.terminate();\n",
  "html": "<p>The sum is calculated in a worker thread.</p>", "note": WORKER_NOTE},
 "beginner": [
  "JavaScript in a page runs on one **main thread**, which also handles clicks and drawing. A long calculation there freezes the page.",
  "A **Web Worker** runs a script on a separate thread. Heavy work moves there and the page stays responsive.",
  "The page and the worker talk only by **messages**: `worker.postMessage(data)` sends, and `onmessage = (event) => ...` receives `event.data`.",
  "Workers have no access to the DOM (`document`, `window`). They compute and send results back; the page updates the screen."
 ],
 "professional": [
  "Messages are copied with the **structured clone** algorithm: objects, arrays, Maps, Dates and typed arrays survive; functions and DOM nodes cannot be sent.",
  "Large binary data (an `ArrayBuffer`) can be **transferred** instead of copied: `postMessage(buffer, [buffer])`. It moves instantly but becomes unusable (length 0) on the sending side.",
  "Wrap request and response in a promise with an id per request, so several calls can be in flight and each `await` gets the right answer.",
  "Listen for `error` events, `terminate()` workers you no longer need, and only use a worker when the work is long enough to outweigh the cost of starting it and copying data."
 ],
 "definitions": [
  {"term": "Main thread", "definition": "The thread that runs page scripts, handles events and renders the page."},
  {"term": "Web Worker", "definition": "A script running on a background thread that communicates with the page through messages."},
  {"term": "postMessage", "definition": "Sends data to a worker or from a worker back to the page."},
  {"term": "Structured clone", "definition": "The algorithm that copies message data between threads."},
  {"term": "Transferable", "definition": "An object, such as an ArrayBuffer, whose ownership can move to another thread without copying."}
 ],
 "visual": {"object": "object-078", "title": "Web Worker communication explorer", "caption": "Send messages between the page and a worker and watch the main thread stay free."},
 "examples": [
  DEX("first-worker", "A worker round trip", "Send a number, get a result, with the page free in the meantime.", "<p id=\"status\">Working…</p>", """
    const source = `
      onmessage = (event) => {
        const { from, to } = event.data;
        let count = 0;
        for (let n = from; n <= to; n++) {
          let prime = n > 1;
          for (let d = 2; d * d <= n; d++) if (n % d === 0) { prime = false; break; }
          if (prime) count++;
        }
        postMessage({ count });
      };
    `;
    const worker = new Worker(URL.createObjectURL(new Blob([source], { type: "text/javascript" })));
    const reply = new Promise((resolve) => worker.addEventListener("message", (e) => resolve(e.data), { once: true }));
    worker.postMessage({ from: 1, to: 100000 });
    console.log("message sent; the page is still free");
    const { count } = await reply;
    document.querySelector("#status").textContent = count + " primes below 100,000";
    console.log(document.querySelector("#status").textContent);
    worker.terminate();
   """, ["message sent; the page is still free", "9592 primes below 100,000"], ["Trying to use document inside the worker."], "Time the calculation inside the worker with performance.now().", ["Worker", "postMessage", "onmessage"], "web workers", "image processing", api="Web Workers"),
  DEX("clone", "Messages are copies", "Changing the original after sending does not change what the worker received.", "<p>Structured clone</p>", """
    const worker = new Worker(URL.createObjectURL(new Blob([`
      onmessage = (e) => {
        const d = e.data;
        postMessage({ items: d.items.length, when: d.when instanceof Date, map: d.tags instanceof Map, name: d.name });
      };
    `], { type: "text/javascript" })));
    const ask = (data) => new Promise((resolve) => { worker.onmessage = (e) => resolve(e.data); worker.postMessage(data); });
    const order = { name: "ord-1", items: ["lamp"], when: new Date(0), tags: new Map([["gift", true]]) };
    const pending = ask(order);
    order.items.push("pen", "mug");
    console.log(await pending);
    try { worker.postMessage({ run: () => 1 }); } catch (e) { console.log(e.name); }
    worker.terminate();
   """, ["{items: 1, when: true, map: true, name: \"ord-1\"}", "DataCloneError"], ["Expecting the worker to see later changes, or trying to send a function."], "Send a Set and check it arrives.", ["structured clone", "DataCloneError"], "web workers", "order processing", difficulty="intermediate", api="Web Workers"),
  DEX("rpc", "A promise-based worker client", "Ids match each reply to its request, so calls can overlap.", "<p>Worker client</p>", """
    const source = `
      const tasks = {
        square: (n) => n * n,
        reverse: (s) => s.split("").reverse().join(""),
        fail: () => { throw new Error("Task failed on purpose"); }
      };
      onmessage = ({ data: { id, task, input } }) => {
        try { postMessage({ id, ok: true, value: tasks[task](input) }); }
        catch (err) { postMessage({ id, ok: false, error: err.message }); }
      };
    `;
    function createWorkerClient(src) {
      const worker = new Worker(URL.createObjectURL(new Blob([src], { type: "text/javascript" })));
      const waiting = new Map();
      let nextId = 1;
      worker.onmessage = ({ data }) => {
        const { resolve, reject } = waiting.get(data.id);
        waiting.delete(data.id);
        data.ok ? resolve(data.value) : reject(new Error(data.error));
      };
      return {
        run: (task, input) => new Promise((resolve, reject) => {
          const id = nextId++;
          waiting.set(id, { resolve, reject });
          worker.postMessage({ id, task, input });
        }),
        close: () => worker.terminate()
      };
    }
    const client = createWorkerClient(source);
    console.log(await Promise.all([client.run("square", 12), client.run("reverse", "worker")]));
    try { await client.run("fail"); } catch (e) { console.log("caught: " + e.message); }
    client.close();
   """, ["[144, \"rekrow\"]", "caught: Task failed on purpose"], ["Using one shared onmessage resolver, so overlapping calls get each other's answers."], "Add a sum task for arrays.", ["promises", "request ids"], "web workers", "data dashboard", difficulty="advanced", api="Web Workers"),
  DEX("transfer", "Transferring a buffer", "A transferred ArrayBuffer moves to the worker without copying and is emptied on the page.", "<p>Transfer</p>", """
    const worker = new Worker(URL.createObjectURL(new Blob([`
      onmessage = (e) => {
        const bytes = new Uint8Array(e.data);
        for (let i = 0; i < bytes.length; i++) bytes[i] = 255 - bytes[i];
        postMessage(e.data, [e.data]);
      };
    `], { type: "text/javascript" })));
    const pixels = new Uint8Array([0, 100, 200, 255]);
    const back = new Promise((resolve) => { worker.onmessage = (e) => resolve(new Uint8Array(e.data)); });
    worker.postMessage(pixels.buffer, [pixels.buffer]);
    console.log("after sending, page length:", pixels.byteLength);
    console.log("inverted:", Array.from(await back));
    worker.terminate();
   """, ["after sending, page length: 0", "inverted: [255, 155, 55, 0]"], ["Using a buffer after transferring it."], "Send a copy instead and compare the lengths.", ["transferables", "ArrayBuffer"], "web workers", "image processing", difficulty="advanced", api="Web Workers")
 ],
 "exercises": [
  {"type": "A", "slug": "dom-in-worker", "title": "The worker cannot update the page", "objective": "Keep DOM work on the main thread.", "env": "dom",
   "html": "<p id=\"out\">waiting</p>",
   "starter": """
    const worker = new Worker(URL.createObjectURL(new Blob([`
      onmessage = (e) => {
        const total = e.data.reduce((s, n) => s + n, 0);
        document.querySelector("#out").textContent = "Total: " + total;
      };
    `], { type: "text/javascript" })));
    const finished = new Promise((resolve) => {
      worker.onmessage = (e) => resolve(e.data);
      worker.onerror = (e) => { e.preventDefault(); resolve("worker error"); };
    });
    worker.postMessage([5, 10, 20]);
    const reply = await finished;
    if (typeof reply === "number") document.querySelector("#out").textContent = "Total: " + reply;
    console.log(document.querySelector("#out").textContent);
    worker.terminate();
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Total: 35", "waiting", "undefined", "Total: 0"], "answer": 1, "explanation": "document does not exist in a worker, so the worker throws and the page never gets a total."},
   "instructions": ["Predict, then run.", "Make the worker send the total back with `postMessage(total)` and let the page update the paragraph.", "Press **Run Tests**."],
   "sampleInput": "[5, 10, 20]", "expectedOutput": "Total: 35",
   "hints": ["Which thread owns the DOM?", "Workers only compute and send messages.", "Replace the document line in the worker with postMessage(total);"],
   "solution": """
    const worker = new Worker(URL.createObjectURL(new Blob([`
      onmessage = (e) => {
        const total = e.data.reduce((s, n) => s + n, 0);
        postMessage(total);
      };
    `], { type: "text/javascript" })));
    const finished = new Promise((resolve) => {
      worker.onmessage = (e) => resolve(e.data);
      worker.onerror = (e) => { e.preventDefault(); resolve("worker error"); };
    });
    worker.postMessage([5, 10, 20]);
    const reply = await finished;
    if (typeof reply === "number") document.querySelector("#out").textContent = "Total: " + reply;
    console.log(document.querySelector("#out").textContent);
    worker.terminate();
   """,
   "tests": [{"name": "The page shows the total", "kind": "output", "expect": ["Total: 35"]}]},
  {"type": "B", "slug": "worker-promise", "title": "Wrap a worker in a promise", "objective": "Turn a message round trip into an awaitable function.", "env": "dom",
   "html": "<p>Word counter</p>",
   "starter": """
    const source = `
      onmessage = (e) => {
        const words = e.data.toLowerCase().match(/[a-z']+/g) || [];
        const counts = {};
        for (const w of words) counts[w] = (counts[w] || 0) + 1;
        postMessage(counts);
      };
    `;
    // countWords(text) returns a promise for the counts object.
    // Create ONE worker from source and reuse it; resolve with the reply.
    const counts = await countWords("The cat and the hat. The end!");
    console.log(counts.the, counts.cat, Object.keys(counts).length);
   """,
   "instructions": ["Create the worker once, outside `countWords`.", "`countWords(text)` posts the text and resolves with `event.data` from the next message (use `{ once: true }`).", "Press **Run Tests**."],
   "sampleInput": "The cat and the hat. The end!", "expectedOutput": "3 1 5",
   "hints": ["const worker = new Worker(URL.createObjectURL(new Blob([source], { type: \"text/javascript\" })));", "return new Promise((resolve) => { worker.addEventListener(\"message\", (e) => resolve(e.data), { once: true }); worker.postMessage(text); });", "Await countWords as in the test line."],
   "solution": """
    const source = `
      onmessage = (e) => {
        const words = e.data.toLowerCase().match(/[a-z']+/g) || [];
        const counts = {};
        for (const w of words) counts[w] = (counts[w] || 0) + 1;
        postMessage(counts);
      };
    `;
    const worker = new Worker(URL.createObjectURL(new Blob([source], { type: "text/javascript" })));
    function countWords(text) {
      return new Promise((resolve) => {
        worker.addEventListener("message", (e) => resolve(e.data), { once: true });
        worker.postMessage(text);
      });
    }
    const counts = await countWords("The cat and the hat. The end!");
    console.log(counts.the, counts.cat, Object.keys(counts).length);
   """,
   "tests": [{"name": "Prints the counts", "kind": "output", "expect": ["3 1 5"]}, {"name": "countWords returns a promise", "kind": "value", "expr": "countWords(\"a a b\").then((c) => c.a)", "expect": 2}]},
  {"type": "C", "slug": "image-filter-worker", "title": "A grayscale filter in a worker", "objective": "Process canvas pixels on a background thread.", "env": "dom",
   "html": CANVAS, "css": CANVAS_CSS,
   "starter": """
    const canvas = document.querySelector("#c");
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = "#ff0000"; ctx.fillRect(0, 0, 100, 120);
    ctx.fillStyle = "#0000ff"; ctx.fillRect(100, 0, 100, 120);
    // 1. Write a worker that receives ImageData.data (a Uint8ClampedArray's buffer, transferred),
    //    converts every pixel to gray = Math.round(0.3 * r + 0.59 * g + 0.11 * b), and transfers it back.
    // 2. grayscale(ctx) reads the pixels, sends them, waits, and puts the result back on the canvas.
    // 3. Print the colour of pixel (50, 60) and (150, 60) after grayscale as "r,g,b".
   """,
   "instructions": ["Write the worker source and `async function grayscale(ctx)`.", "Transfer the buffer both ways (`postMessage(buffer, [buffer])`).", "Print `77,77,77` and `28,28,28`. Press **Run Tests**."],
   "sampleInput": "red and blue halves", "expectedOutput": "77,77,77\n28,28,28",
   "hints": ["const image = ctx.getImageData(0, 0, w, h); send image.data.buffer.", "In the worker: const px = new Uint8ClampedArray(e.data); loop i += 4.", "Back on the page: new ImageData(new Uint8ClampedArray(buffer), w, h) then ctx.putImageData(image, 0, 0)."],
   "solution": """
    const canvas = document.querySelector("#c");
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = "#ff0000"; ctx.fillRect(0, 0, 100, 120);
    ctx.fillStyle = "#0000ff"; ctx.fillRect(100, 0, 100, 120);
    const worker = new Worker(URL.createObjectURL(new Blob([`
      onmessage = (e) => {
        const px = new Uint8ClampedArray(e.data);
        for (let i = 0; i < px.length; i += 4) {
          const gray = Math.round(0.3 * px[i] + 0.59 * px[i + 1] + 0.11 * px[i + 2]);
          px[i] = px[i + 1] = px[i + 2] = gray;
        }
        postMessage(e.data, [e.data]);
      };
    `], { type: "text/javascript" })));
    async function grayscale(ctx) {
      const { width, height } = ctx.canvas;
      const image = ctx.getImageData(0, 0, width, height);
      const buffer = await new Promise((resolve) => {
        worker.addEventListener("message", (e) => resolve(e.data), { once: true });
        worker.postMessage(image.data.buffer, [image.data.buffer]);
      });
      ctx.putImageData(new ImageData(new Uint8ClampedArray(buffer), width, height), 0, 0);
    }
    await grayscale(ctx);
    const at = (x, y) => Array.from(ctx.getImageData(x, y, 1, 1).data.slice(0, 3)).join(",");
    console.log(at(50, 60));
    console.log(at(150, 60));
   """,
   "tests": [{"name": "Prints the gray values", "kind": "output", "expect": ["77,77,77", "28,28,28"]}, {"name": "Uses a worker", "kind": "check", "code": "return /new Worker\\(/.test(__jspa.source) && /postMessage\\([^)]*\\[/.test(__jspa.source)", "expectText": "a worker and a transfer list are used"}]}
 ],
 "prediction": {"code": "const buf = new ArrayBuffer(8);\nworker.postMessage(buf, [buf]);\nconsole.log(buf.byteLength);\n", "question": "What is printed?", "options": ["8", "0", "undefined", "It throws"], "answer": 1, "explanation": "The buffer was transferred, so the page no longer owns its memory and its length becomes 0."},
 "debugging": "debug-097",
 "scenario": {"title": "Filtering a large photo", "text": "An image editor applies filters to 12-megapixel photos. Running the filter on the main thread froze the page for two seconds. Moving it into a worker, and transferring the pixel buffer instead of copying it, kept the sliders and buttons responsive while a progress bar showed the work.", "code": "const pixels = 12_000_000 * 4;\nconsole.log((pixels / 1024 / 1024).toFixed(0) + \" MB of pixel data\");\n"},
 "quiz": [
  Q("q-097-1", "Concept", "Why use a Web Worker?", ["To access the DOM faster", "To run heavy work without blocking the page", "To store data", "To make requests"], 1, ["Workers have no DOM.", "Correct.", "No.", "fetch works on the main thread too."]),
  Q("q-097-2", "Concept", "How do the page and a worker communicate?", ["Shared variables", "Messages with postMessage", "The DOM", "Cookies"], 1, ["They do not share variables.", "Correct.", "No DOM in workers.", "No."]),
  Q("q-097-3", "Identify the bug", "Why does the worker throw?", ["postMessage is wrong", "document is not available in a worker", "The loop is too long", "Blob URLs fail"], 1, ["It is fine.", "Correct.", "Not the error.", "They work."], "onmessage = () => { document.body.textContent = \"done\"; };"),
  Q("q-097-4", "Predict the output", "What happens?", ["The function arrives", "A DataCloneError", "undefined arrives", "Nothing"], 1, ["Functions cannot be cloned.", "Correct.", "It throws first.", "It throws."], "worker.postMessage({ fn: () => 1 });"),
  Q("q-097-5", "Concept", "What does transferring an ArrayBuffer do?", ["Copies it", "Moves it without copying and empties the sender's buffer", "Shares it", "Deletes it"], 1, ["Not a copy.", "Correct.", "That is SharedArrayBuffer.", "It moves."]),
  Q("q-097-6", "Compare two solutions", "Several requests to one worker can overlap. Which matches replies correctly?", ["One shared resolve variable", "A request id with a Map of waiting promises", "setTimeout", "A global flag"], 1, ["Replies get mixed up.", "Correct.", "Guessing.", "Not enough."])
 ],
 "summary": ["Workers run code on a background thread.", "Communicate with postMessage and message events.", "Data is copied by structured clone or transferred.", "Workers cannot touch the DOM; the page renders results."],
 "relatedProject": "project-37", "next": "lesson-098",
 "prompts": PR("Web Workers", "Explain Web Workers using a restaurant kitchen and the front of house as the analogy.", "Give me five worker messaging snippets and ask what each side receives.", "My page freezes while processing a large file.", "Create three exercises on worker messages, promises and transfers.", "Review my worker code for DOM access, missing error handling and unnecessary copies.")
}
D97 = {"id": "debug-097", "slug": "worker-reply-mixup", "lesson": "lesson-097", "level": 4, "category": "Web Workers", "title": "Answers arrive for the wrong question", "env": "dom",
 "html": "<p>Two calculations</p>",
 "problem": "Two calculations are sent to a worker at the same time. The slow one (a sum) should give 5050 and the fast one (a double) 42, but both promises receive the same answer.",
 "reproduce": ["Press **Run Code**.", "Compare each label with its value.", "Check how each reply is matched to its request."],
 "expected": "sum: 5050, double: 42", "actual": "sum: 42, double: 42",
 "broken": """
  const worker = new Worker(URL.createObjectURL(new Blob([`
    onmessage = ({ data }) => {
      const reply = () => postMessage({ id: data.id, value: data.task === "sum" ? 5050 : data.input * 2 });
      data.task === "sum" ? setTimeout(reply, 50) : reply();
    };
  `], { type: "text/javascript" })));
  let nextId = 1;
  function run(task, input) {
    return new Promise((resolve) => {
      worker.onmessage = (e) => resolve(e.data.value);
      worker.postMessage({ id: nextId++, task, input });
    });
  }
  const [sum, double] = await Promise.race([
    Promise.all([run("sum"), run("double", 21)]),
    new Promise((r) => setTimeout(() => r(["(no answer)", 42]), 400))
  ]);
  console.log("sum: " + sum + ", double: " + double);
  worker.terminate();
 """,
 "fixed": """
  const worker = new Worker(URL.createObjectURL(new Blob([`
    onmessage = ({ data }) => {
      const reply = () => postMessage({ id: data.id, value: data.task === "sum" ? 5050 : data.input * 2 });
      data.task === "sum" ? setTimeout(reply, 50) : reply();
    };
  `], { type: "text/javascript" })));
  let nextId = 1;
  const waiting = new Map();
  worker.onmessage = (e) => {
    waiting.get(e.data.id)(e.data.value);
    waiting.delete(e.data.id);
  };
  function run(task, input) {
    return new Promise((resolve) => {
      const id = nextId++;
      waiting.set(id, resolve);
      worker.postMessage({ id, task, input });
    });
  }
  const [sum, double] = await Promise.race([
    Promise.all([run("sum"), run("double", 21)]),
    new Promise((r) => setTimeout(() => r(["(no answer)", 42]), 400))
  ]);
  console.log("sum: " + sum + ", double: " + double);
  worker.terminate();
 """,
 "hints": ["How many onmessage handlers exist after the second call?", "The second call replaced the first handler, so the first promise never gets its reply.", "Use one handler and a Map from request id to resolve function."],
 "tests": [{"name": "Each answer matches its request", "kind": "output", "expect": ["sum: 5050, double: 42"]}],
 "rootCause": "Each call replaced worker.onmessage, so only the latest promise could ever resolve, and replies were not matched to requests by id.",
 "prevention": ["Register one message handler per worker.", "Tag each request with an id and keep a Map of pending promises.", "Test overlapping calls where the first one is slower."]}

# ------------------------------------------------------------------ Lesson 98
FILE_HTML = "<label>Choose a file <input type=\"file\" id=\"file\" accept=\".csv,text/csv\"></label>\n<p id=\"out\"></p>"
L98 = {
 "number": 98,
 "openingQuestion": "A user drops a spreadsheet export onto your page. How does JavaScript read that file, check it, and offer a cleaned-up version to download, all without a server?",
 "objective": "Work with File and Blob objects: read files from inputs, check type and size, read text and bytes, slice large files, and create downloads with object URLs.",
 "prerequisites": ["lesson-079", "lesson-062"], "estimatedMinutes": 50, "skills": ["files", "blobs"],
 "starter": {"code": "const file = new File([\"name,qty\\nlamp,2\\npen,10\\n\"], \"stock.csv\", { type: \"text/csv\" });\nconsole.log(file.name, file.type, file.size + \" bytes\");\nconst text = await file.text();\nconsole.log(text.trim().split(\"\\n\").length - 1, \"rows\");\n",
  "html": FILE_HTML, "note": "The code runner cannot open your real files, so examples build File objects in code or place them in the file input. In your own browser, a person picks the file."},
 "beginner": [
  "A **Blob** is a chunk of raw data with a type (such as `text/csv` or `image/png`). A **File** is a Blob with a name and a last-modified date.",
  "When someone picks files in `<input type=\"file\">`, `input.files` holds a list of File objects. Listen for the `change` event.",
  "Read a file with promise methods: `await file.text()` for text, `await file.arrayBuffer()` for bytes. (The older `FileReader` does the same with events.)",
  "You can create files in JavaScript too: `new Blob([text], { type })` and offer them as a download with a link."
 ],
 "professional": [
  "Never trust a file: check `size` before reading, check the type and extension, and handle parsing errors. The `accept` attribute is only a hint to the file picker.",
  "`blob.slice(start, end)` makes a cheap view of part of a file, so you can read a header or process a large file in chunks without loading all of it.",
  "`URL.createObjectURL(blob)` gives a temporary URL for an image preview or a download link (`<a download=\"name.csv\">`). Call `URL.revokeObjectURL` when you are done to free memory.",
  "Files never leave the device unless your code uploads them, which makes client-side processing a good privacy choice. For uploads, send the File in a `FormData` body."
 ],
 "definitions": [
  {"term": "Blob", "definition": "An immutable chunk of raw data with a MIME type."},
  {"term": "File", "definition": "A Blob with a file name and last-modified date, usually chosen by the user."},
  {"term": "MIME type", "definition": "A label such as text/csv or image/png describing the format of data."},
  {"term": "Object URL", "definition": "A temporary blob: URL created with URL.createObjectURL that points at a Blob in memory."},
  {"term": "Blob.slice", "definition": "Creates a new Blob for a byte range of an existing one without copying it."}
 ],
 "visual": {"object": "object-079", "title": "File processing laboratory", "caption": "Inspect a file's name, type and size, read part of it, and build a download from the result."},
 "examples": [
  DEX("input-change", "Reading a chosen file", "The change event gives you File objects; read them with text().", FILE_HTML, """
    const input = document.querySelector("#file");
    input.addEventListener("change", async () => {
      const [file] = input.files;
      if (!file) return;
      const text = await file.text();
      const rows = text.trim().split("\\n").slice(1);
      document.querySelector("#out").textContent = file.name + ": " + rows.length + " rows";
      console.log(document.querySelector("#out").textContent);
    });
    // Simulate a person choosing a file (in your browser they would use the picker)
    const picked = new File(["product,price\\nlamp,24.99\\nmug,9.75\\npen,3.25\\n"], "prices.csv", { type: "text/csv" });
    const transfer = new DataTransfer();
    transfer.items.add(picked);
    input.files = transfer.files;
    input.dispatchEvent(new Event("change"));
    await new Promise((r) => setTimeout(r, 50));
    console.log(input.files.length, input.files[0].name);
   """, ["prices.csv: 3 rows", "1 prices.csv"], ["Reading input.value, which is only a fake path, instead of input.files."], "Support choosing several files with the multiple attribute.", ["input files", "change event", "file.text()"], "files", "CSV importer", api="File API"),
  DEX("validate", "Checking files before reading", "Size and type checks come first; reading is the last step.", FILE_HTML, """
    const MAX = 1024;
    function checkFile(file) {
      if (file.size === 0) return "empty file";
      if (file.size > MAX) return "too large (" + file.size + " bytes, max " + MAX + ")";
      if (!file.name.toLowerCase().endsWith(".csv") && file.type !== "text/csv") return "not a CSV file";
      return "ok";
    }
    const files = [
      new File(["a,b\\n1,2"], "data.csv", { type: "text/csv" }),
      new File(["x".repeat(5000)], "huge.csv", { type: "text/csv" }),
      new File(["GIF89a"], "photo.gif", { type: "image/gif" }),
      new File([], "blank.csv")
    ];
    for (const f of files) console.log(f.name + ": " + checkFile(f));
   """, ["data.csv: ok", "huge.csv: too large (5000 bytes, max 1024)", "photo.gif: not a CSV file", "blank.csv: empty file"], ["Relying on the accept attribute: people can still pick any file."], "Also reject files whose first line has no comma.", ["validation", "file size", "MIME type"], "files", "upload form", difficulty="intermediate", api="File API"),
  DEX("bytes-slice", "Bytes and slices", "Read just the first bytes to identify a format, without loading the whole file.", FILE_HTML, """
    const signatures = { "89504e47": "PNG image", "47494638": "GIF image", "25504446": "PDF document" };
    async function identify(blob) {
      const head = new Uint8Array(await blob.slice(0, 4).arrayBuffer());
      const hex = Array.from(head, (b) => b.toString(16).padStart(2, "0")).join("");
      return signatures[hex] || "unknown (" + hex + ")";
    }
    const png = new Blob([new Uint8Array([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a, 0, 0, 0, 0])]);
    const pdf = new Blob(["%PDF-1.7 ..."]);
    const fake = new File(["hello"], "photo.png", { type: "image/png" });
    for (const b of [png, pdf, fake]) console.log(await identify(b));
    console.log(png.size, png.slice(4).size);
   """, ["PNG image", "PDF document", "unknown (68656c6c)", "12 8"], ["Trusting a file's name or type: photo.png can contain anything."], "Add the JPEG signature ffd8ff.", ["arrayBuffer", "slice", "magic numbers"], "files", "upload checker", difficulty="advanced", api="Blob"),
  DEX("download", "Creating a download", "Build a Blob, point a link at it with an object URL, and set the download name.", "<a id=\"save\">Download report</a>", """
    const rows = [["city", "temp"], ["Toronto", 4], ["Lisbon", 19], ["Oslo", -3]];
    const csv = rows.map((r) => r.join(",")).join("\\n") + "\\n";
    const blob = new Blob([csv], { type: "text/csv" });
    const url = URL.createObjectURL(blob);
    const link = document.querySelector("#save");
    link.href = url;
    link.download = "weather-report.csv";
    console.log(link.download, blob.type, blob.size + " bytes");
    console.log(url.startsWith("blob:"));
    console.log((await (await fetch(url)).text()).split("\\n")[2]);
    URL.revokeObjectURL(url);
   """, ["weather-report.csv text/csv 38 bytes", "true", "Lisbon,19"], ["Never revoking object URLs, which keeps the data in memory."], "Add a JSON download as well.", ["Blob", "createObjectURL", "download attribute"], "files", "report export", difficulty="intermediate", api="Blob")
 ],
 "exercises": [
  {"type": "A", "slug": "input-value-path", "title": "The file name is a fake path", "objective": "Read files from input.files.", "env": "dom",
   "html": FILE_HTML,
   "starter": """
    const input = document.querySelector("#file");
    function describeChoice() {
      const name = input.value;
      return name ? "You chose " + name : "No file";
    }
    const t = new DataTransfer();
    t.items.add(new File(["a,b"], "orders.csv", { type: "text/csv" }));
    input.files = t.files;
    console.log(describeChoice());
   """,
   "prediction": {"question": "What does the starter print?", "options": ["You chose orders.csv", "No file", "You chose C:\\fakepath\\orders.csv (or an empty value)", "It throws"], "answer": 2, "explanation": "input.value is not the file: browsers give a fake path (or nothing when files are set from script). The real File objects are in input.files."},
   "instructions": ["Predict, then run.", "Use `input.files[0]` and its `name` so the output is `You chose orders.csv (3 bytes)`.", "Press **Run Tests**."],
   "sampleInput": "orders.csv", "expectedOutput": "You chose orders.csv (3 bytes)",
   "hints": ["Where are the File objects?", "input.files is a list of File objects.", "const file = input.files[0]; return file ? \"You chose \" + file.name + \" (\" + file.size + \" bytes)\" : \"No file\";"],
   "solution": """
    const input = document.querySelector("#file");
    function describeChoice() {
      const file = input.files[0];
      return file ? "You chose " + file.name + " (" + file.size + " bytes)" : "No file";
    }
    const t = new DataTransfer();
    t.items.add(new File(["a,b"], "orders.csv", { type: "text/csv" }));
    input.files = t.files;
    console.log(describeChoice());
   """,
   "tests": [{"name": "Prints the real file name", "kind": "output", "expect": ["You chose orders.csv (3 bytes)"]}]},
  {"type": "B", "slug": "csv-to-objects", "title": "Parse a CSV file", "objective": "Read a File and turn its rows into objects.", "env": "dom",
   "html": FILE_HTML,
   "starter": """
    // async parseCsvFile(file) reads the text and returns an array of objects keyed by the header row.
    // Ignore empty lines; trim every cell; convert cells that look like numbers into numbers.
    const file = new File(["name, price ,stock\\nDesk lamp,24.99,12\\n\\nNotebook,4.5,40\\n"], "products.csv", { type: "text/csv" });
    const products = await parseCsvFile(file);
    console.log(products);
   """,
   "instructions": ["Write `parseCsvFile(file)` using `await file.text()`.", "Number conversion: a trimmed cell that is not empty and `!isNaN(Number(cell))` becomes a number.", "Press **Run Tests**."],
   "sampleInput": "products.csv", "expectedOutput": "[{name: \"Desk lamp\", price: 24.99, stock: 12}, {name: \"Notebook\", price: 4.5, stock: 40}]",
   "hints": ["const lines = text.split(/\\r?\\n/).filter((l) => l.trim());", "const headers = lines[0].split(\",\").map((h) => h.trim());", "Object.fromEntries(headers.map((h, i) => [h, convert(cells[i])]))"],
   "solution": """
    const convert = (cell) => { const t = cell.trim(); return t !== "" && !isNaN(Number(t)) ? Number(t) : t; };
    async function parseCsvFile(file) {
      const text = await file.text();
      const lines = text.split(/\\r?\\n/).filter((l) => l.trim());
      const headers = lines[0].split(",").map((h) => h.trim());
      return lines.slice(1).map((line) => {
        const cells = line.split(",");
        return Object.fromEntries(headers.map((h, i) => [h, convert(cells[i] ?? "")]));
      });
    }
    const file = new File(["name, price ,stock\\nDesk lamp,24.99,12\\n\\nNotebook,4.5,40\\n"], "products.csv", { type: "text/csv" });
    const products = await parseCsvFile(file);
    console.log(products);
   """,
   "tests": [{"name": "Prints the objects", "kind": "output", "expect": ["[{name: \"Desk lamp\", price: 24.99, stock: 12}, {name: \"Notebook\", price: 4.5, stock: 40}]"]}, {"name": "Windows line endings", "kind": "value", "expr": "parseCsvFile(new File([\"a,b\\r\\n1,x\\r\\n\"], \"w.csv\")).then((r) => r[0])", "expect": {"a": 1, "b": "x"}}]},
  {"type": "C", "slug": "clean-and-download", "title": "Clean a file and offer a download", "objective": "Read, transform and export a file.", "env": "dom",
   "html": FILE_HTML + "\n<a id=\"download\" hidden>Download cleaned file</a>",
   "starter": """
    // When a file is chosen (change event):
    //  - reject files over 2000 bytes: #out shows "File too large"
    //  - otherwise remove duplicate lines (keep the first), trim each line, drop empty lines
    //  - create a text/csv Blob, set #download href to an object URL, download = "clean-" + file.name, and unhide it
    //  - #out shows "<kept> lines kept, <removed> removed"
    // A finished promise must resolve after the handler is done, so the test lines below can check the result.
    const input = document.querySelector("#file");
    const t = new DataTransfer();
    t.items.add(new File(["a,1\\n a,1\\nb,2\\n\\nb,2\\nc,3\\n"], "list.csv", { type: "text/csv" }));
    input.files = t.files;
    input.dispatchEvent(new Event("change"));
    await finished;
    const link = document.querySelector("#download");
    console.log(document.querySelector("#out").textContent);
    console.log(link.download, link.hidden, link.href.startsWith("blob:"));
    console.log(JSON.stringify(await (await fetch(link.href)).text()));
   """,
   "instructions": ["Create `let done; const finished = new Promise((r) => (done = r));` and call `done()` at the end of the handler.", "Count removed lines as duplicates plus empty lines.", "Press **Run Tests**."],
   "sampleInput": "list.csv with duplicates", "expectedOutput": "3 lines kept, 3 removed\nclean-list.csv false true\n\"a,1\\nb,2\\nc,3\\n\"",
   "hints": ["const lines = text.split(\"\\n\").map((l) => l.trim());", "Use a Set to keep only the first copy of each non-empty line.", "removed = lines.length - kept.length (count the final empty line from the trailing newline too, then check your numbers against the expected output)."],
   "solution": """
    let done;
    const finished = new Promise((r) => (done = r));
    const input = document.querySelector("#file");
    const out = document.querySelector("#out");
    input.addEventListener("change", async () => {
      const file = input.files[0];
      if (!file) return done();
      if (file.size > 2000) { out.textContent = "File too large"; return done(); }
      const lines = (await file.text()).replace(/\\n$/, "").split("\\n").map((l) => l.trim());
      const kept = [...new Set(lines.filter((l) => l))];
      const blob = new Blob([kept.join("\\n") + "\\n"], { type: "text/csv" });
      const link = document.querySelector("#download");
      link.href = URL.createObjectURL(blob);
      link.download = "clean-" + file.name;
      link.hidden = false;
      out.textContent = kept.length + " lines kept, " + (lines.length - kept.length) + " removed";
      done();
    });
    const t = new DataTransfer();
    t.items.add(new File(["a,1\\n a,1\\nb,2\\n\\nb,2\\nc,3\\n"], "list.csv", { type: "text/csv" }));
    input.files = t.files;
    input.dispatchEvent(new Event("change"));
    await finished;
    const link = document.querySelector("#download");
    console.log(document.querySelector("#out").textContent);
    console.log(link.download, link.hidden, link.href.startsWith("blob:"));
    console.log(JSON.stringify(await (await fetch(link.href)).text()));
   """,
   "tests": [{"name": "Cleans and links the file", "kind": "output", "expect": ["3 lines kept, 3 removed", "clean-list.csv false true", "\"a,1\\nb,2\\nc,3\\n\""]}]}
 ],
 "prediction": {"code": "const blob = new Blob([\"héllo\"]);\nconsole.log(blob.size);\n", "question": "What is printed?", "options": ["5", "6", "10", "undefined"], "answer": 1, "explanation": "Blob size counts bytes. Text is stored as UTF-8, where é takes two bytes."},
 "debugging": "debug-098",
 "scenario": {"title": "A private CSV cleaner", "text": "A finance team needs to remove duplicate rows from bank exports, but the files must not be uploaded anywhere. A small page reads the chosen file with the File API, cleans it in the browser and offers the result as a download, so the data never leaves the computer.", "code": "const cleaned = new Blob([\"date,amount\\n\"], { type: \"text/csv\" });\nconsole.log(cleaned.type, cleaned.size);\n"},
 "quiz": [
  Q("q-098-1", "Concept", "Where are the files a person picked?", ["input.value", "input.files", "document.files", "window.files"], 1, ["Only a fake path.", "Correct.", "No.", "No."]),
  Q("q-098-2", "Concept", "What is a File?", ["A path string", "A Blob with a name and last-modified date", "A URL", "A DOM element"], 1, ["No.", "Correct.", "No.", "No."]),
  Q("q-098-3", "Predict the output", "What is printed?", ["10", "4", "6", "0"], 1, ["slice makes a smaller blob.", "Correct.", "No.", "No."], "console.log(new Blob([\"0123456789\"]).slice(2, 6).size);"),
  Q("q-098-4", "Identify the bug", "Why does memory keep growing as people export reports?", ["Blobs are large", "Object URLs are never revoked", "fetch is used", "download is wrong"], 1, ["Not by itself.", "Correct.", "Unrelated.", "Unrelated."], "link.href = URL.createObjectURL(blob); // every export"),
  Q("q-098-5", "Concept", "Does accept=\".csv\" guarantee a CSV file?", ["Yes", "No: it is only a hint to the picker", "Only in Chrome", "Only for drag and drop"], 1, ["People can choose all files.", "Correct.", "No.", "No."]),
  Q("q-098-6", "Compare two solutions", "Checking a 2 GB file's format. Better?", ["await file.text() then inspect", "await file.slice(0, 8).arrayBuffer()", "Upload it first", "Read it with FileReader as text"], 1, ["Loads 2 GB.", "Correct: read only the header.", "Unnecessary.", "Loads it all."])
 ],
 "summary": ["Files are Blobs with names, read with text() and arrayBuffer().", "Read input.files in a change handler.", "Validate size and content before trusting a file.", "Create downloads with Blob, object URLs and the download attribute."],
 "relatedProject": "project-37", "next": "lesson-099",
 "prompts": PR("the File and Blob APIs", "Explain Blobs, Files and object URLs using parcels and delivery labels as the analogy.", "Give me five File API snippets and ask what each prints.", "My file upload page reads huge files and freezes.", "Create three exercises on reading, validating and exporting files.", "Review my file handling for missing validation and leaked object URLs.")
}
D98 = {"id": "debug-098", "slug": "missing-await-text", "lesson": "lesson-098", "level": 4, "category": "File API", "title": "The importer finds no rows", "env": "dom",
 "html": FILE_HTML,
 "problem": "A CSV importer should count 2 rows in the chosen file, but it reports 0 and a strange value.",
 "reproduce": ["Press **Run Code**.", "Log typeof text.", "Check how the file is read."],
 "expected": "rows: 2", "actual": "rows: 0 ([object Promise])",
 "broken": """
  function countRows(file) {
    const text = file.text();
    const rows = String(text).split("\\n").filter((l) => l.includes(",")).slice(1);
    return "rows: " + rows.length + (rows.length ? "" : " (" + String(text) + ")");
  }
  const file = new File(["name,qty\\nlamp,2\\npen,10\\n"], "stock.csv", { type: "text/csv" });
  console.log(await countRows(file));
 """,
 "fixed": """
  async function countRows(file) {
    const text = await file.text();
    const rows = String(text).split("\\n").filter((l) => l.includes(",")).slice(1);
    return "rows: " + rows.length + (rows.length ? "" : " (" + String(text) + ")");
  }
  const file = new File(["name,qty\\nlamp,2\\npen,10\\n"], "stock.csv", { type: "text/csv" });
  console.log(await countRows(file));
 """,
 "hints": ["What does file.text() return?", "A promise for the text, not the text.", "Make countRows async and await file.text()."],
 "tests": [{"name": "Counts the rows", "kind": "output", "expect": ["rows: 2"]}],
 "rootCause": "file.text() returns a promise. Without await, the code split the string \"[object Promise]\", which has no rows.",
 "prevention": ["Await text() and arrayBuffer().", "Make file-reading functions async.", "Log typeof when a value looks strange."]}

# ------------------------------------------------------------------ Lesson 99
OFFLINE_HTML = "<p>Status: <strong id=\"status\">online</strong></p>\n<ul id=\"log\"></ul>"
CACHE_SIM = """
    // A small stand-in for the Cache Storage API (the sandboxed runner has no service workers or caches).
    function createCache() {
      const store = new Map();
      return {
        async match(url) { return store.has(url) ? new Response(store.get(url).body, { status: store.get(url).status, headers: { "X-From-Cache": "yes" } }) : undefined; },
        async put(url, response) { store.set(url, { body: await response.clone().text(), status: response.status }); },
        async keys() { return [...store.keys()]; },
        async delete(url) { return store.delete(url); }
      };
    }"""
L99 = {
 "number": 99,
 "openingQuestion": "On a train with no signal, some web apps still open and show your notes, while others show a dinosaur. What makes the difference?",
 "objective": "Explain service workers and offline-first design: the service worker lifecycle, the Cache Storage API, caching strategies, online and offline events, and update handling.",
 "prerequisites": ["lesson-085", "lesson-097", "lesson-073"], "estimatedMinutes": 55, "skills": ["offline", "service-workers"],
 "starter": {"code": "console.log(\"online:\", navigator.onLine);\nconsole.log(\"service workers here:\", \"serviceWorker\" in navigator);\nlet cachesHere;\ntry { cachesHere = typeof caches !== \"undefined\"; } catch (e) { cachesHere = \"blocked (\" + e.name + \")\"; }\nconsole.log(\"caches here:\", cachesHere);\n// In your own site, registration looks like this:\nconst registration = `if (\"serviceWorker\" in navigator) {\n  navigator.serviceWorker.register(\"/sw.js\");\n}`;\nconsole.log(registration.split(\"\\n\")[1].trim());\n",
  "html": OFFLINE_HTML, "note": "The code runner is a sandboxed page without service workers or Cache Storage, so this lesson's examples use a small cache stand-in with the same methods. The downloadable example includes a real sw.js to try on your own site."},
 "beginner": [
  "A **service worker** is a script the browser runs in the background for your site. It sits between your pages and the network and can answer requests itself.",
  "With the **Cache Storage API** (`caches.open`, `cache.put`, `cache.match`) a service worker saves responses, so pages and data can load with no connection.",
  "Service workers need **HTTPS** (or localhost) and are registered from a page with `navigator.serviceWorker.register(\"/sw.js\")`.",
  "`navigator.onLine` and the `online` and `offline` events tell a page when the connection changes, so it can show a message or queue changes."
 ],
 "professional": [
  "Lifecycle: **install** (pre-cache the app shell), **activate** (delete old caches), then **fetch** events for every request in scope. A new version waits until old tabs close unless you call `skipWaiting()`.",
  "Strategies: **cache first** for versioned static files, **network first** for data that should be fresh, and **stale-while-revalidate** to answer instantly from cache and refresh in the background.",
  "Version cache names (`app-v3`) and delete old ones on activate, or users keep stale files forever. Never cache personal API responses in a shared cache without thinking about sign-out.",
  "Offline-first apps also queue user changes (in IndexedDB, Lesson 74) and send them when the `online` event fires. `navigator.onLine === true` only means a network exists, not that the server is reachable."
 ],
 "definitions": [
  {"term": "Service worker", "definition": "A background script that can intercept network requests for its site and work offline."},
  {"term": "Cache Storage", "definition": "A browser store of request and response pairs, used by service workers and pages."},
  {"term": "App shell", "definition": "The minimal HTML, CSS and JavaScript needed to show the interface, cached for offline use."},
  {"term": "Cache first", "definition": "A strategy that answers from the cache and only uses the network on a miss."},
  {"term": "Network first", "definition": "A strategy that tries the network and falls back to the cache when it fails."}
 ],
 "visual": {"object": "object-080", "title": "Offline cache explorer", "caption": "Switch the network on and off and watch each caching strategy answer requests."},
 "examples": [
  DEX("lifecycle", "A service worker file", "The three events every offline-capable service worker handles.", OFFLINE_HTML, """
    const sw = `
    const CACHE = "notes-v2";
    const SHELL = ["/", "/app.css", "/app.js"];
    self.addEventListener("install", (event) => {
      event.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)));
    });
    self.addEventListener("activate", (event) => {
      event.waitUntil(caches.keys().then((keys) =>
        Promise.all(keys.filter((k) => k !== CACHE).map((k) => caches.delete(k)))));
    });
    self.addEventListener("fetch", (event) => {
      event.respondWith(caches.match(event.request).then((hit) => hit || fetch(event.request)));
    });`;
    const events = [...sw.matchAll(/addEventListener\\("(\\w+)"/g)].map((m) => m[1]);
    console.log("handles:", events.join(", "));
    console.log("cache name:", sw.match(/CACHE = "([^"]+)"/)[1]);
   """, ["handles: install, activate, fetch", "cache name: notes-v2"], ["Forgetting event.waitUntil, so the browser finishes installing before the cache is filled."], "Add a message event that calls self.skipWaiting().", ["service worker lifecycle", "install", "activate", "fetch"], "offline", "offline notes", api="Service Worker"),
  DEX("cache-first", "Cache first", "Answer from the cache when possible; fetch and store on a miss.", OFFLINE_HTML, CACHE_SIM + """
    const cache = createCache();
    let online = true;
    const network = (url) => online ? fetch(url) : Promise.reject(new TypeError("Failed to fetch"));
    async function cacheFirst(url) {
      const hit = await cache.match(url);
      if (hit) return { from: "cache", data: await hit.json() };
      const res = await network(url);
      if (res.ok) await cache.put(url, res);
      return { from: "network", data: await res.json() };
    }
    const url = "https://api.example.com/products/1";
    const first = await cacheFirst(url);
    online = false;
    const second = await cacheFirst(url);
    console.log(first.from, first.data.name);
    console.log(second.from, second.data.name, "(while offline)");
    try { await cacheFirst("https://api.example.com/products/2"); } catch (e) { console.log("miss while offline: " + e.message); }
   """, ["network Desk lamp", "cache Desk lamp (while offline)", "miss while offline: Failed to fetch"], ["Using cache first for data that changes, so users never see updates."], "Cache only responses with res.ok.", ["cache first", "Cache Storage"], "offline", "offline notes", difficulty="intermediate", api="Cache Storage"),
  DEX("network-first", "Network first with a cache fallback", "Fresh data when online; the last good copy when offline.", OFFLINE_HTML, CACHE_SIM + """
    const cache = createCache();
    let online = true;
    const network = (url) => online ? fetch(url) : Promise.reject(new TypeError("Failed to fetch"));
    async function networkFirst(url) {
      try {
        const res = await network(url);
        if (res.ok) await cache.put(url, res.clone());
        return { from: "network", data: await res.json() };
      } catch (err) {
        const hit = await cache.match(url);
        if (hit) return { from: "cache", data: await hit.json() };
        throw err;
      }
    }
    const url = "https://api.example.com/weather?city=Oslo";
    for (const state of [true, false]) {
      online = state;
      const r = await networkFirst(url);
      console.log((state ? "online: " : "offline: ") + r.from + ", " + r.data.city + " " + r.data.tempC + "°C");
    }
    console.log("cached:", await cache.keys());
   """, ["online: network, Oslo -3°C", "offline: cache, Oslo -3°C", "cached: [\"https://api.example.com/weather?city=Oslo\"]"], ["Reading the body before caching it: a body can only be read once, so clone first."], "Show the age of cached data.", ["network first", "fallback"], "offline", "weather dashboard", difficulty="intermediate", api="Cache Storage"),
  DEX("online-events", "Online and offline events with a queue", "Queue changes while offline and send them when the connection returns.", OFFLINE_HTML, """
    const queue = [];
    const status = document.querySelector("#status");
    const log = (text) => { const li = document.createElement("li"); li.textContent = text; document.querySelector("#log").append(li); console.log(text); };
    async function save(note, isOnline) {
      if (!isOnline) { queue.push(note); log("queued: " + note.title); return; }
      const res = await fetch("https://api.example.com/todos", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(note) });
      log("saved #" + (await res.json()).id + ": " + note.title);
    }
    window.addEventListener("offline", () => { status.textContent = "offline"; });
    window.addEventListener("online", async () => {
      status.textContent = "online";
      while (queue.length) await save(queue.shift(), true);
      log("queue empty");
    });
    window.dispatchEvent(new Event("offline"));
    await save({ title: "Buy stamps" }, false);
    await save({ title: "Call Ben" }, false);
    console.log("status:", status.textContent, "| queued:", queue.length);
    window.dispatchEvent(new Event("online"));
    await new Promise((r) => setTimeout(r, 150));
   """, ["queued: Buy stamps", "queued: Call Ben", "status: offline | queued: 2", "saved #4: Buy stamps", "saved #5: Call Ben", "queue empty"], ["Losing changes made offline because they were only sent once."], "Store the queue in localStorage so it survives a reload.", ["online/offline events", "sync queue"], "offline", "offline notes", difficulty="advanced", api="Network Information")
 ],
 "exercises": [
  {"type": "A", "slug": "body-used", "title": "Caching breaks the response", "objective": "Clone a response before reading it twice.", "env": "dom",
   "html": OFFLINE_HTML,
   "starter": CACHE_SIM + """
    const cache = createCache();
    async function load(url) {
      const res = await fetch(url);
      const data = await res.json();
      await cache.put(url, res);
      return data.name;
    }
    try {
      console.log(await load("https://api.example.com/products/4"));
      console.log("cached:", (await cache.keys()).length);
    } catch (e) {
      console.log(e.name);
    }
   """,
   "prediction": {"question": "What does the starter print?", "options": ["Gel pens then cached: 1", "TypeError", "undefined", "cached: 0"], "answer": 1, "explanation": "The body was already read by res.json(), so cloning it inside cache.put fails with a TypeError."},
   "instructions": ["Predict, then run.", "Store a copy for the cache before reading the body, so the output is `Gel pens` and `cached: 1`.", "Press **Run Tests**."],
   "sampleInput": "product 4", "expectedOutput": "Gel pens\ncached: 1",
   "hints": ["Can a response body be read twice?", "No: once res.json() has run, the body is used.", "await cache.put(url, res.clone()); before const data = await res.json();"],
   "solution": CACHE_SIM + """
    const cache = createCache();
    async function load(url) {
      const res = await fetch(url);
      await cache.put(url, res.clone());
      const data = await res.json();
      return data.name;
    }
    try {
      console.log(await load("https://api.example.com/products/4"));
      console.log("cached:", (await cache.keys()).length);
    } catch (e) {
      console.log(e.name);
    }
   """,
   "tests": [{"name": "Loads and caches", "kind": "output", "expect": ["Gel pens", "cached: 1"]}]},
  {"type": "B", "slug": "cache-cleanup", "title": "Delete old cache versions", "objective": "Write the activate step's cleanup logic.", "env": "dom",
   "html": OFFLINE_HTML,
   "starter": """
    // oldCaches(keys, current, prefix) returns the cache names to delete:
    // names that start with prefix but are not current. Other apps' caches (other prefixes) must be kept.
    const keys = ["notes-v1", "notes-v2", "notes-v3", "fonts-v1", "notes-images-v1"];
    console.log(oldCaches(keys, "notes-v3", "notes-v"));
    console.log(oldCaches(["notes-v3"], "notes-v3", "notes-v"));
   """,
   "instructions": ["Write `oldCaches(keys, current, prefix)`.", "It must be pure (just filtering names), so a service worker's activate handler can use it with `caches.keys()`.", "Press **Run Tests**."],
   "sampleInput": "five cache names", "expectedOutput": "[\"notes-v1\", \"notes-v2\"]\n[]",
   "hints": ["Use filter.", "k.startsWith(prefix) && k !== current", "notes-images-v1 does not start with notes-v."],
   "solution": """
    const oldCaches = (keys, current, prefix) => keys.filter((k) => k.startsWith(prefix) && k !== current);
    const keys = ["notes-v1", "notes-v2", "notes-v3", "fonts-v1", "notes-images-v1"];
    console.log(oldCaches(keys, "notes-v3", "notes-v"));
    console.log(oldCaches(["notes-v3"], "notes-v3", "notes-v"));
   """,
   "tests": [{"name": "Finds old versions", "kind": "output", "expect": ["[\"notes-v1\", \"notes-v2\"]", "[]"]}, {"name": "Keeps other prefixes", "kind": "value", "expr": "oldCaches([\"app-v1\", \"x-v1\"], \"app-v2\", \"app-v\")", "expect": ["app-v1"]}]},
  {"type": "C", "slug": "stale-while-revalidate", "title": "Stale while revalidate", "objective": "Answer from the cache instantly and refresh it in the background.", "env": "dom",
   "html": OFFLINE_HTML,
   "starter": CACHE_SIM + """
    const cache = createCache();
    // staleWhileRevalidate(url) returns { from, data, refresh }:
    //  - on a cache hit: from "cache", the cached data, and refresh = a promise that fetches, updates the cache and resolves to the new data
    //  - on a miss: fetch, cache, from "network", and refresh = Promise.resolve(data)
    // Demo: GET /todos/2, then PATCH it to { "title": "Build the weather app" } with fetch, then call again.
    // Print: "<from>: <title>" for each call, then after awaiting the second refresh, "refreshed: <title>".
   """,
   "instructions": ["Write `staleWhileRevalidate(url)` using the cache stand-in.", "The second call must answer from the cache with the old title, then the refresh brings the new title.", "Press **Run Tests**."],
   "sampleInput": "todo 2", "expectedOutput": "network: Build the weather widget\ncache: Build the weather widget\nrefreshed: Build the weather app",
   "hints": ["const hit = await cache.match(url);", "const refresh = fetch(url).then(async (res) => { await cache.put(url, res.clone()); return res.json(); });", "On a hit return { from: \"cache\", data: await hit.json(), refresh }."],
   "solution": CACHE_SIM + """
    const cache = createCache();
    async function staleWhileRevalidate(url) {
      const hit = await cache.match(url);
      const update = () => fetch(url).then(async (res) => { await cache.put(url, res.clone()); return res.json(); });
      if (hit) return { from: "cache", data: await hit.json(), refresh: update() };
      const data = await update();
      return { from: "network", data, refresh: Promise.resolve(data) };
    }
    const url = "https://api.example.com/todos/2";
    const first = await staleWhileRevalidate(url);
    console.log(first.from + ": " + first.data.title);
    await fetch(url, { method: "PATCH", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ title: "Build the weather app" }) });
    const second = await staleWhileRevalidate(url);
    console.log(second.from + ": " + second.data.title);
    console.log("refreshed: " + (await second.refresh).title);
   """,
   "tests": [{"name": "Stale first, then refreshed", "kind": "output", "expect": ["network: Build the weather widget", "cache: Build the weather widget", "refreshed: Build the weather app"]}, {"name": "The cache holds the new title", "kind": "value", "expr": "cache.match(\"https://api.example.com/todos/2\").then((r) => r.json()).then((t) => t.title)", "expect": "Build the weather app"}]}
 ],
 "prediction": {"code": "// sw.js uses cache first for /app.js.\n// You deploy a new app.js but keep the cache name \"app-v1\".\n", "question": "What do returning visitors get?", "options": ["The new app.js", "The old cached app.js", "An error", "A blank page"], "answer": 1, "explanation": "Cache first answers from the cache, and nothing deleted the old entry. Change the cache name and clean up old caches on activate."},
 "debugging": "debug-099",
 "scenario": {"title": "Field inspections without signal", "text": "Inspectors fill in checklists in basements with no mobile signal. The app's service worker caches the interface, each checklist is saved to IndexedDB and queued, and the queue is sent when the online event fires, so no inspection is lost.", "code": "// On a page this listener goes on window; an EventTarget stands in here.\nconst connection = new EventTarget();\nconst queue = [\"checklist-17\"];\nconnection.addEventListener(\"online\", () => console.log(\"sending\", queue.length));\nconnection.dispatchEvent(new Event(\"online\"));\n"},
 "quiz": [
  Q("q-099-1", "Concept", "What can a service worker do?", ["Change the DOM directly", "Intercept network requests and answer from a cache", "Run on any http:// site", "Replace JavaScript"], 1, ["It has no DOM.", "Correct.", "It needs HTTPS or localhost.", "No."]),
  Q("q-099-2", "Concept", "Which event is used to pre-cache the app shell?", ["fetch", "install", "activate", "message"], 1, ["Fetch serves requests.", "Correct.", "Activate cleans up.", "No."]),
  Q("q-099-3", "Concept", "Which strategy suits frequently changing data?", ["Cache only", "Cache first", "Network first", "Never cache"], 2, ["Never fresh.", "Stale data.", "Correct.", "Then no offline support."]),
  Q("q-099-4", "Identify the bug", "Why do users keep getting the old version?", ["fetch is slow", "The cache name never changes and old caches are not deleted", "HTTPS is missing", "The page is too big"], 1, ["Not the cause.", "Correct.", "Then it would not install.", "No."], "const CACHE = \"app\"; // never versioned"),
  Q("q-099-5", "Predict the output", "Calling res.json() and then cache.put(url, res). What happens?", ["Works", "A TypeError: the body was already used", "The cache stores an empty response", "Nothing"], 1, ["Bodies can be read once.", "Correct: clone first.", "It throws.", "It throws."]),
  Q("q-099-6", "Compare two solutions", "Instant load and fresh data on the next visit?", ["Network first", "Stale-while-revalidate", "Cache only", "No service worker"], 1, ["Waits for the network.", "Correct.", "Never refreshes.", "No offline support."])
 ],
 "summary": ["Service workers intercept requests and enable offline apps.", "Install caches the shell; activate removes old caches.", "Choose cache first, network first or stale-while-revalidate per resource.", "Queue offline changes and sync on the online event."],
 "relatedProject": "project-38", "next": "lesson-100",
 "prompts": PR("service workers and offline apps", "Explain service workers and caching strategies using a personal assistant who keeps copies of documents as the analogy.", "Give me five resources and ask which caching strategy each needs.", "My site keeps showing an old version after I deploy.", "Create three exercises on caching strategies and offline queues.", "Review my service worker for missing cache versioning and unsafe caching.")
}
D99 = {"id": "debug-099", "slug": "cached-error-response", "lesson": "lesson-099", "level": 4, "category": "Offline", "title": "The product stays \"not found\" forever", "env": "dom",
 "html": OFFLINE_HTML,
 "problem": "A product page briefly returned an error. Later the server works again, but the page keeps showing the error, because the error was cached.",
 "reproduce": ["Press **Run Code**.", "Check which responses were stored in the cache.", "Look at when cache.put is called."],
 "expected": "first: error 404\nsecond: Notebook", "actual": "first: error 404\nsecond: error 404",
 "broken": CACHE_SIM.replace("\n    ", "\n  ") + """
  const cache = createCache();
  let id = 99;
  const urlFor = () => "https://api.example.com/products/" + id;
  async function cacheFirst(key) {
    const hit = await cache.match(key);
    const res = hit || await fetch(urlFor());
    if (!hit) await cache.put(key, res.clone());
    return res.ok ? (await res.json()).name : "error " + res.status;
  }
  console.log("first: " + await cacheFirst("product-page"));
  id = 2;
  console.log("second: " + await cacheFirst("product-page"));
 """,
 "fixed": CACHE_SIM.replace("\n    ", "\n  ") + """
  const cache = createCache();
  let id = 99;
  const urlFor = () => "https://api.example.com/products/" + id;
  async function cacheFirst(key) {
    const hit = await cache.match(key);
    const res = hit || await fetch(urlFor());
    if (!hit && res.ok) await cache.put(key, res.clone());
    return res.ok ? (await res.json()).name : "error " + res.status;
  }
  console.log("first: " + await cacheFirst("product-page"));
  id = 2;
  console.log("second: " + await cacheFirst("product-page"));
 """,
 "hints": ["Which responses should be cached?", "Only successful ones; an error is cached here too.", "Add res.ok to the condition before cache.put."],
 "tests": [{"name": "Errors are not cached", "kind": "output", "expect": ["first: error 404", "second: Notebook"]}],
 "rootCause": "The cache-first function stored every response, including the 404, so later requests were answered from the cached error.",
 "prevention": ["Only cache responses with res.ok.", "Version and expire cached data.", "Test the strategy with an error followed by a success."]}

# ------------------------------------------------------------------ Lesson 100
APP_HTML = "<input id=\"q\" placeholder=\"Search products\" aria-label=\"Search products\">\n<p id=\"status\" role=\"status\"></p>\n<ul id=\"results\"></ul>"
L100 = {
 "number": 100,
 "openingQuestion": "You can now fetch data, draw, use workers, files and caches. How do professionals combine all of that into an app that stays fast, robust and usable on every device?",
 "objective": "Combine browser capabilities into a robust app: feature detection and progressive enhancement, debounced and cancellable requests, performance measurement, global error handling and cleanup.",
 "prerequisites": ["lesson-085", "lesson-096", "lesson-097", "lesson-099"], "estimatedMinutes": 60, "skills": ["browser-apps", "performance"],
 "starter": {"code": "const features = {\n  fetch: \"fetch\" in window,\n  workers: typeof Worker === \"function\",\n  canvas: !!document.createElement(\"canvas\").getContext,\n  serviceWorker: \"serviceWorker\" in navigator,\n  clipboard: !!(navigator.clipboard && navigator.clipboard.writeText)\n};\nfor (const [name, ok] of Object.entries(features)) console.log((ok ? \"yes \" : \"no  \") + name);\n",
  "html": APP_HTML, "note": "Feature detection checks what this browser (here, the sandboxed preview) supports before using it."},
 "beginner": [
  "**Feature detection** checks whether the browser supports something before using it: `if (\"serviceWorker\" in navigator) ...`. Never guess from the browser's name.",
  "**Progressive enhancement**: the core task works with basic features, and better features are added where available.",
  "A search box should not send a request on every key press. **Debouncing** waits until typing pauses, and an **AbortController** cancels requests that are no longer needed.",
  "Keep users informed: show loading, empty and error states in the page (and in an element with `role=\"status\"` for screen readers)."
 ],
 "professional": [
  "Measure, do not guess: `performance.now()`, `performance.mark()` and `performance.measure()` time your own code; the browser's Performance panel shows long tasks that block input.",
  "Handle the unexpected globally: `window.addEventListener(\"error\")` and `\"unhandledrejection\"` catch what local code missed, so you can log it and show a friendly message.",
  "Every listener, timer, observer, worker and request you start should have a matching cleanup (`removeEventListener`, `clearTimeout`, `terminate`, `abort`). An `AbortSignal` passed to `addEventListener` removes many listeners at once.",
  "Guard against race conditions: when responses can arrive out of order, cancel the old request or ignore stale results, so the screen always matches the latest input."
 ],
 "definitions": [
  {"term": "Feature detection", "definition": "Checking whether a capability exists before using it."},
  {"term": "Progressive enhancement", "definition": "Building a working core experience first and adding richer features where supported."},
  {"term": "Debounce", "definition": "Delaying an action until input has paused for a set time."},
  {"term": "Race condition", "definition": "A bug where the result depends on the order in which asynchronous work finishes."},
  {"term": "Cleanup", "definition": "Releasing listeners, timers, workers and requests when they are no longer needed."}
 ],
 "visual": {"object": "object-077", "title": "Animation frame visualizer", "caption": "See frames, long tasks and idle time on a timeline, and how moving work off the main thread changes it."},
 "examples": [
  DEX("debounce-abort", "A debounced, cancellable search", "Wait for typing to pause, cancel the previous request and render the latest results.", APP_HTML, """
    const input = document.querySelector("#q");
    const status = document.querySelector("#status");
    const results = document.querySelector("#results");
    let timer, controller, requests = 0;
    function debounce(fn, ms) {
      return (...args) => { clearTimeout(timer); timer = setTimeout(() => fn(...args), ms); };
    }
    async function search(term) {
      controller?.abort();
      controller = new AbortController();
      status.textContent = "Searching…";
      requests++;
      try {
        const res = await fetch("https://api.example.com/products?q=" + encodeURIComponent(term), { signal: controller.signal });
        const list = await res.json();
        results.replaceChildren(...list.map((p) => Object.assign(document.createElement("li"), { textContent: p.name })));
        status.textContent = list.length ? list.length + " results for " + term : "No results for " + term;
      } catch (e) {
        if (e.name !== "AbortError") status.textContent = "Search failed";
      }
    }
    input.addEventListener("input", debounce(() => search(input.value.trim()), 100));
    for (const text of ["l", "la", "lam", "lamp"]) { input.value = text; input.dispatchEvent(new Event("input")); }
    await new Promise((r) => setTimeout(r, 300));
    console.log("requests sent:", requests);
    console.log(status.textContent, "|", [...results.children].map((li) => li.textContent).join(", "));
   """, ["requests sent: 1", "1 results for lamp | Desk lamp"], ["Sending a request on every keystroke and rendering whichever response arrives last."], "Show 'Type at least 2 letters' for short terms.", ["debounce", "AbortController", "status messages"], "browser apps", "real-time search", api="Fetch, AbortController"),
  DEX("measure", "Measuring with the Performance API", "Mark and measure your own code to find what is slow.", "<p id=\"out\"></p>", """
    function slowSum(n) { let s = 0; for (let i = 0; i < n; i++) s += Math.sqrt(i); return s; }
    function fastSum(n) { let s = 0; for (let i = 0; i < n; i += 100) s += Math.sqrt(i); return s; }
    performance.mark("slow-start"); slowSum(1e6); performance.mark("slow-end");
    performance.mark("fast-start"); fastSum(1e6); performance.mark("fast-end");
    const slow = performance.measure("slow", "slow-start", "slow-end").duration;
    const fast = performance.measure("fast", "fast-start", "fast-end").duration;
    console.log("measures:", performance.getEntriesByType("measure").map((m) => m.name).join(", "));
    console.log("fast is quicker:", fast < slow);
    performance.clearMarks(); performance.clearMeasures();
    console.log("entries after clearing:", performance.getEntriesByType("measure").length);
   """, ["measures: slow, fast", "fast is quicker: true", "entries after clearing: 0"], ["Optimising code without measuring which part is slow."], "Measure a DOM update of 1,000 list items.", ["performance.mark", "performance.measure"], "browser apps", "performance tuning", difficulty="intermediate", api="Performance"),
  DEX("global-errors", "Global error handling", "A last line of defence that logs problems and tells the user.", "<p id=\"banner\" hidden role=\"alert\"></p>", """
    const reported = [];
    function report(kind, message) {
      reported.push(kind + ": " + message);
      const banner = document.querySelector("#banner");
      banner.textContent = "Something went wrong. Your work is saved; please try again.";
      banner.hidden = false;
    }
    window.addEventListener("unhandledrejection", (event) => { event.preventDefault(); report("promise", event.reason.message); });
    window.addEventListener("error", (event) => { event.preventDefault(); report("error", event.message.replace(/^Uncaught \\w+: /, "")); });
    // Simulate the two events the browser fires for uncaught problems
    // (real uncaught errors would also be reported by the academy's console).
    window.dispatchEvent(new ErrorEvent("error", { message: "Chart failed to draw", error: new Error("Chart failed to draw") }));
    const failed = Promise.reject(new Error("Sync server unavailable"));
    failed.catch(() => {});
    window.dispatchEvent(new PromiseRejectionEvent("unhandledrejection", { promise: failed, reason: new Error("Sync server unavailable"), cancelable: true }));
    console.log(reported);
    console.log(document.querySelector("#banner").hidden);
   """, ["[\"error: Chart failed to draw\", \"promise: Sync server unavailable\"]", "false"], ["Relying on global handlers instead of handling expected errors where they happen."], "Send the reports to the practice API's /echo endpoint.", ["error event", "unhandledrejection"], "browser apps", "monitoring", difficulty="advanced", api="Window events"),
  DEX("cleanup", "One signal to clean up everything", "An AbortController removes listeners and cancels requests when a view closes.", "<button id=\"b\">Click</button><p id=\"out\"></p>", """
    function openView() {
      const controller = new AbortController();
      const { signal } = controller;
      let clicks = 0;
      document.querySelector("#b").addEventListener("click", () => clicks++, { signal });
      window.addEventListener("resize", () => {}, { signal });
      const load = fetch("https://api.example.com/slow?ms=500", { signal }).then(() => "loaded", (e) => e.name);
      return { close: () => controller.abort(), clicks: () => clicks, load };
    }
    const view = openView();
    const button = document.querySelector("#b");
    button.click(); button.click();
    view.close();
    button.click();
    console.log("clicks counted:", view.clicks());
    console.log("request:", await view.load);
   """, ["clicks counted: 2", "request: AbortError"], ["Closing a view but leaving its listeners and requests running."], "Add a setInterval that is also cleared on close.", ["AbortSignal", "cleanup"], "browser apps", "single-page app", difficulty="advanced", api="AbortController")
 ],
 "exercises": [
  {"type": "A", "slug": "stale-results", "title": "Old results overwrite new ones", "objective": "Ignore or cancel stale responses.", "env": "dom",
   "html": APP_HTML,
   "starter": """
    const status = document.querySelector("#status");
    async function search(term, delay) {
      const res = await fetch("https://api.example.com/products?q=" + term + "&delay=" + delay);
      const list = await res.json();
      status.textContent = term + ": " + list.map((p) => p.name).join(", ");
    }
    // The user types "pen" (slow response) and then "lamp" (fast response).
    await Promise.all([search("pen", 120), search("lamp", 20)]);
    console.log(status.textContent);
   """,
   "prediction": {"question": "What does the starter print?", "options": ["lamp: Desk lamp", "pen: Gel pens", "Both lines", "Nothing"], "answer": 1, "explanation": "The older, slower request finishes last and overwrites the newer results."},
   "instructions": ["Predict, then run.", "Make sure only the latest search updates the page (cancel the previous request with an AbortController, or ignore results that are not the latest). The output must be `lamp: Desk lamp`.", "Press **Run Tests**."],
   "sampleInput": "pen then lamp", "expectedOutput": "lamp: Desk lamp",
   "hints": ["Keep track of the latest search.", "An AbortController per search can cancel the previous one.", "Catch the AbortError so the cancelled search does nothing."],
   "solution": """
    const status = document.querySelector("#status");
    let controller;
    async function search(term, delay) {
      controller?.abort();
      controller = new AbortController();
      try {
        const res = await fetch("https://api.example.com/products?q=" + term + "&delay=" + delay, { signal: controller.signal });
        const list = await res.json();
        status.textContent = term + ": " + list.map((p) => p.name).join(", ");
      } catch (e) {
        if (e.name !== "AbortError") throw e;
      }
    }
    await Promise.all([search("pen", 120), search("lamp", 20)]);
    console.log(status.textContent);
   """,
   "tests": [{"name": "Shows the latest search", "kind": "output", "expect": ["lamp: Desk lamp"]}]},
  {"type": "B", "slug": "debounce-fn", "title": "Write debounce", "objective": "Implement a reusable debounce helper.", "env": "dom",
   "html": APP_HTML,
   "starter": """
    // debounce(fn, ms) returns a function that delays calling fn until it has not been called for ms.
    // fn receives the arguments of the LAST call. Each debounced function has its own timer.
    const calls = [];
    const save = debounce((text) => calls.push(text), 50);
    save("a"); save("ab"); save("abc");
    setTimeout(() => save("abcd"), 120);
    await new Promise((r) => setTimeout(r, 250));
    console.log(calls);
   """,
   "instructions": ["Write `debounce(fn, ms)` with a timer variable inside it (a closure).", "Clear the previous timer on each call.", "Press **Run Tests**."],
   "sampleInput": "four calls", "expectedOutput": "[\"abc\", \"abcd\"]",
   "hints": ["function debounce(fn, ms) { let timer; return (...args) => { ... }; }", "clearTimeout(timer);", "timer = setTimeout(() => fn(...args), ms);"],
   "solution": """
    function debounce(fn, ms) {
      let timer;
      return (...args) => {
        clearTimeout(timer);
        timer = setTimeout(() => fn(...args), ms);
      };
    }
    const calls = [];
    const save = debounce((text) => calls.push(text), 50);
    save("a"); save("ab"); save("abc");
    setTimeout(() => save("abcd"), 120);
    await new Promise((r) => setTimeout(r, 250));
    console.log(calls);
   """,
   "tests": [{"name": "Only the last call of each burst runs", "kind": "output", "expect": ["[\"abc\", \"abcd\"]"]}, {"name": "Separate timers", "kind": "value", "expr": "new Promise((resolve) => { const got = []; const a = debounce((x) => got.push(x), 10), b = debounce((x) => got.push(x), 10); a(\"A\"); b(\"B\"); setTimeout(() => resolve(got.sort()), 60); })", "expect": ["A", "B"]}]},
  {"type": "C", "slug": "product-search-app", "title": "A complete product search", "objective": "Combine debouncing, cancellation, states and accessibility.", "env": "dom",
   "html": APP_HTML,
   "starter": """
    // Build the search for #q, #status and #results:
    //  - debounce input by 80 ms; terms shorter than 2 letters: status "Type at least 2 letters", clear results, no request
    //  - cancel the previous request (AbortController); while loading, status "Searching…"
    //  - success: one <li> per product "Name - $price" (2 decimals), status "<n> result(s)"
    //  - no matches: status "No products match <term>"
    //  - failure (not ok or network error, but not AbortError): status "Search is unavailable"
    // Expose a `requests` counter. Then run the demo below.
    const input = document.querySelector("#q");
    const type = async (text) => { input.value = text; input.dispatchEvent(new Event("input")); await new Promise((r) => setTimeout(r, 200)); };
    await type("p");
    console.log(document.querySelector("#status").textContent);
    await type("pe"); input.value = "pen"; input.dispatchEvent(new Event("input"));
    await new Promise((r) => setTimeout(r, 200));
    console.log(document.querySelector("#status").textContent, "|", document.querySelector("#results").textContent);
    await type("zzz");
    console.log(document.querySelector("#status").textContent);
    console.log("requests:", requests);
   """,
   "instructions": ["Write the handler, `render` helpers and the `requests` counter above the demo.", "Use `encodeURIComponent` for the term.", "Press **Run Tests**."],
   "sampleInput": "p, pe, pen, zzz", "expectedOutput": "Type at least 2 letters\n1 result(s) | Gel pens - $3.25\nNo products match zzz\nrequests: 3",
   "hints": ["let requests = 0, controller, timer; at the top.", "The demo types \"pe\" and waits, so \"pe\" is one request; then \"pen\" is another; \"zzz\" is the third.", "results.replaceChildren(...items) clears and fills the list in one step."],
   "solution": """
    const input = document.querySelector("#q");
    const statusEl = document.querySelector("#status");
    const resultsEl = document.querySelector("#results");
    let requests = 0, controller, timer;
    const showStatus = (text) => { statusEl.textContent = text; };
    const showResults = (list) => resultsEl.replaceChildren(...list.map((p) => Object.assign(document.createElement("li"), { textContent: p.name + " - $" + p.price.toFixed(2) })));
    async function runSearch(term) {
      controller?.abort();
      if (term.length < 2) { showResults([]); return showStatus("Type at least 2 letters"); }
      controller = new AbortController();
      showStatus("Searching…");
      requests++;
      try {
        const res = await fetch("https://api.example.com/products?q=" + encodeURIComponent(term), { signal: controller.signal });
        if (!res.ok) throw new Error("HTTP " + res.status);
        const list = await res.json();
        showResults(list);
        showStatus(list.length ? list.length + " result(s)" : "No products match " + term);
      } catch (e) {
        if (e.name === "AbortError") return;
        showResults([]);
        showStatus("Search is unavailable");
      }
    }
    input.addEventListener("input", () => {
      clearTimeout(timer);
      timer = setTimeout(() => runSearch(input.value.trim()), 80);
    });
    const type = async (text) => { input.value = text; input.dispatchEvent(new Event("input")); await new Promise((r) => setTimeout(r, 200)); };
    await type("p");
    console.log(document.querySelector("#status").textContent);
    await type("pe"); input.value = "pen"; input.dispatchEvent(new Event("input"));
    await new Promise((r) => setTimeout(r, 200));
    console.log(document.querySelector("#status").textContent, "|", document.querySelector("#results").textContent);
    await type("zzz");
    console.log(document.querySelector("#status").textContent);
    console.log("requests:", requests);
   """,
   "tests": [{"name": "Runs the demo", "kind": "output", "expect": ["Type at least 2 letters", "1 result(s) | Gel pens - $3.25", "No products match zzz", "requests: 3"]}, {"name": "The status is announced", "kind": "value", "expr": "document.querySelector(\"#status\").getAttribute(\"role\")", "expect": "status"}]}
 ],
 "prediction": {"code": "const c = new AbortController();\nbutton.addEventListener(\"click\", () => console.log(\"hi\"), { signal: c.signal });\nc.abort();\nbutton.click();\n", "question": "What is printed?", "options": ["hi", "Nothing", "AbortError", "It throws"], "answer": 1, "explanation": "Aborting the signal removed the listener, so the click does nothing."},
 "debugging": "debug-100",
 "scenario": {"title": "Shipping a dashboard", "text": "Before launching a dashboard that combines live data, a chart and offline support, the team checks feature support, debounces filters, cancels outdated requests, measures the slowest render, reports global errors, and cleans up when users switch views. The same checklist becomes the release review for every new feature.", "code": "const checklist = [\"feature detection\", \"debounce\", \"abort\", \"measure\", \"errors\", \"cleanup\"];\nconsole.log(checklist.length + \" checks\");\n"},
 "quiz": [
  Q("q-100-1", "Concept", "How should you decide whether to use a browser feature?", ["Check the browser name", "Feature detection", "Always use it", "Never use new features"], 1, ["Unreliable.", "Correct.", "It may not exist.", "Too cautious."]),
  Q("q-100-2", "Concept", "What does debouncing a search input do?", ["Sends a request per key", "Waits until typing pauses before searching", "Caches results", "Cancels all searches"], 1, ["That is the problem.", "Correct.", "No.", "No."]),
  Q("q-100-3", "Identify the bug", "Why does the list sometimes show results for an older term?", ["fetch is slow", "Responses arrive out of order and nothing cancels or ignores stale ones", "The API is wrong", "innerHTML"], 1, ["Speed varies.", "Correct.", "It answers correctly.", "Unrelated."]),
  Q("q-100-4", "Concept", "Which event catches promise rejections nobody handled?", ["error", "unhandledrejection", "rejectionhandled", "abort"], 1, ["That is for thrown errors.", "Correct.", "Fires when handled later.", "No."]),
  Q("q-100-5", "Predict the output", "How many requests are sent?", ["4", "1", "0", "2"], 1, ["They are debounced.", "Correct.", "One is sent.", "No."], "for (const t of [\"l\", \"la\", \"lam\", \"lamp\"]) debouncedSearch(t); // all within 10 ms"),
  Q("q-100-6", "Compare two solutions", "Closing a view with three listeners and a request. Simplest cleanup?", ["Remove each manually", "One AbortController signal passed to all of them", "Reload the page", "Leave them"], 1, ["Works but easy to forget one.", "Correct.", "Heavy-handed.", "Leaks."])
 ],
 "summary": ["Detect features and enhance progressively.", "Debounce input and cancel outdated requests.", "Measure performance and handle errors globally.", "Clean up listeners, timers, workers and requests."],
 "relatedProject": "project-40", "next": "lesson-101",
 "prompts": PR("building robust browser applications", "Explain progressive enhancement, debouncing and cleanup using running a small shop as the analogy.", "Give me five app scenarios and ask which technique each needs.", "My search shows results for the wrong term sometimes.", "Create three exercises combining debouncing, cancellation and error handling.", "Review my app for race conditions, missing cleanup and missing error states.")
}
D100 = {"id": "debug-100", "slug": "listener-leak-on-reopen", "lesson": "lesson-100", "level": 4, "category": "Browser apps", "title": "Each reopen counts clicks twice", "env": "dom",
 "html": "<button id=\"like\">Like</button>",
 "problem": "A panel adds a click listener every time it opens. After opening it three times, one click is counted three times.",
 "reproduce": ["Press **Run Code**.", "Count the listeners after reopening.", "Check what close() removes."],
 "expected": "likes after one click: 1", "actual": "likes after one click: 3",
 "broken": """
  let likes = 0;
  function openPanel() {
    const button = document.querySelector("#like");
    button.addEventListener("click", () => likes++);
    return { close() {} };
  }
  for (let i = 0; i < 3; i++) { const panel = openPanel(); if (i < 2) panel.close(); }
  document.querySelector("#like").click();
  console.log("likes after one click: " + likes);
 """,
 "fixed": """
  let likes = 0;
  function openPanel() {
    const button = document.querySelector("#like");
    const controller = new AbortController();
    button.addEventListener("click", () => likes++, { signal: controller.signal });
    return { close() { controller.abort(); } };
  }
  for (let i = 0; i < 3; i++) { const panel = openPanel(); if (i < 2) panel.close(); }
  document.querySelector("#like").click();
  console.log("likes after one click: " + likes);
 """,
 "hints": ["How many listeners are on the button after three opens?", "close() never removes the listener added by openPanel.", "Pass an AbortController's signal to addEventListener and abort it in close()."],
 "tests": [{"name": "One click counts once", "kind": "output", "expect": ["likes after one click: 1"]}],
 "rootCause": "Each openPanel call added a new listener, and close() did not remove it, so old panels kept counting clicks.",
 "prevention": ["Pair every addEventListener with cleanup.", "Use an AbortSignal for all of a view's listeners.", "Test opening and closing a view several times."]}

if __name__ == "__main__":
    for L in (L96, L97, L98, L99, L100): write_lesson(L)
    for D in (D96, D97, D98, D99, D100): write_debug(D)
    print("module 20 written")
