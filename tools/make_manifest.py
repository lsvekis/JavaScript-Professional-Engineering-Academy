import json, re
def slug(s):
    s = s.lower().replace('&','and')
    s = re.sub(r"[^a-z0-9]+","-",s).strip('-')
    return s
LEVELS = [
 ("Foundations","JavaScript Foundations","#2f7d4f"),
 ("Core Development","Core JavaScript Development","#2563a6"),
 ("Interactive Web Applications","Interactive Web Applications","#7a4cc2"),
 ("Advanced JavaScript","Advanced JavaScript","#b4532a"),
 ("Professional Engineering","Professional JavaScript Engineering","#0f766e"),
 ("Application Mastery","Application Development Mastery","#a3245e"),
]
MODULES = """Discovering JavaScript|What JavaScript is and where it runs;Your first JavaScript program;Statements, expressions and comments;Using the console and understanding output;Reading errors and developing a programming mindset
Variables, Values and Types|Variables with let and const;Strings and template literals;Numbers and mathematical operations;Booleans, null and undefined;Type conversion and type checking
Decisions and Logic|Comparison operators;Logical operators;If, else if and else;Switch statements and conditional expressions;Building decision-making applications
Repetition and Problem-Solving|For loops;While and do-while loops;Break and continue;Nested loops and patterns;Solving problems with iteration
Functions and Reusable Logic|Function declarations and expressions;Parameters and arguments;Return values;Arrow functions;Combining functions into applications
Arrays and Collections|Creating and accessing arrays;Adding and removing elements;Searching and sorting arrays;Iterating over collections;Building collection-based applications
Functional Array Processing|forEach and iteration;map and transformations;filter and selection;reduce and aggregation;Combining array methods into processing pipelines
Objects and Structured Data|Creating JavaScript objects;Properties, methods and dynamic keys;Nested objects and arrays;Object copying and reference behavior;Modeling real-world information
Modern JavaScript Syntax|Destructuring;Spread and rest syntax;Optional chaining;Nullish coalescing and default values;Sets, Maps and modern collection patterns
Scope and JavaScript Behavior|Global, function and block scope;Lexical environments;Closures;Hoisting and the temporal dead zone;Understanding execution contexts
The Document Object Model|Understanding the DOM tree;Selecting elements;Reading and changing content;Creating and removing elements;Updating styles, attributes and classes
Events and Interaction|Event listeners;Event objects;Event bubbling and capturing;Event delegation;Building interactive components
Forms and Validation|Reading form values;Input events and form submission;Native browser validation;Custom validation rules;Accessible form feedback
State and Persistence|Understanding application state;Rendering interfaces from state;Local storage and session storage;JSON serialization;IndexedDB fundamentals
Interactive Application Architecture|Separating data, logic and presentation;Reusable UI components;State-driven rendering;Filtering, searching and pagination;Building maintainable browser applications
Asynchronous Programming|Synchronous and asynchronous execution;Callbacks and timers;Promises;Async and await;The event loop and task queues
APIs and Network Communication|HTTP fundamentals;Fetch and JSON;Query parameters and request headers;POST requests and data submission;Network failures, cancellation and retries
Advanced Objects and Language Features|Prototypes and inheritance;Classes and constructors;Private fields and encapsulation;Composition versus inheritance;Iterators, generators and iterable objects
Modules and Application Architecture|ES module imports and exports;Organizing multi-file applications;Dependency management;Design patterns and reusable services;Refactoring and separation of concerns
Advanced Browser Capabilities|Canvas and graphical applications;Web Workers;File and Blob APIs;Service workers and offline applications;Advanced browser application development
Professional Development Tools|Working with VS Code;Browser developer tools;Git fundamentals;GitHub repositories and collaboration;npm, package.json and project dependencies
Node.js Development|Understanding Node.js;Node.js modules and runtime behavior;Working with files and directories;Environment variables and configuration;Building command-line applications
Server-Side JavaScript|Creating HTTP servers;REST API design;Routing and middleware;Database integration fundamentals;Authentication and authorization concepts
Testing and Software Quality|Unit testing;Integration testing;Test-driven development;Mocking and test fixtures;Regression testing and continuous integration
Security and Performance|Input validation and output encoding;Cross-site scripting and unsafe DOM operations;Secrets, permissions and dependency security;Measuring JavaScript performance;Profiling, optimization and memory management
Professional Application Design|Gathering requirements;Defining acceptance criteria;Designing application architecture;Modeling application data;Planning implementation milestones
Advanced Engineering Patterns|Observer and publish-subscribe patterns;Strategy and factory patterns;Repository and service layers;Dependency injection;Error boundaries and failure recovery
AI-Assisted JavaScript Development|Using AI as a coding partner;Creating precise development prompts;Reviewing and verifying AI-generated code;Debugging and refactoring with AI;Integrating AI into JavaScript applications
Production Readiness|Accessibility engineering;Responsive application interfaces;Build tools and production bundles;Deployment and continuous integration;Monitoring, maintenance and documentation
Professional Portfolio Development|Selecting a portfolio project;Building a complete application;Testing and reviewing the implementation;Documenting and publishing the project;Presenting and extending the finished application""".split("\n")
# lesson slug overrides to match the prompt's example paths
SLUG_OVERRIDE = {1:"what-is-javascript", 2:"first-javascript-program"}
PROJECTS = """Interactive Tip Calculator;Temperature Conversion Studio;Personal Budget Calculator;Grade and Assessment Calculator;Unit Conversion Toolkit;Number Guessing Game;Password Strength Explorer;Interactive Quiz Game;Shopping Cart Price Calculator;Personal Finance Toolkit
Contact Management System;Product Catalogue Explorer;Student Performance Analyzer;Expense Categorization Engine;Inventory Management System;Recipe and Ingredient Organizer;Subscription Cost Analyzer;Sales Data Processing Engine;Survey Results Analyzer;Business Data Analytics Toolkit
Interactive To-Do List;Personal Notes Application;Expense Tracking Dashboard;Interactive Form Builder;Kanban Task Board;Flashcard Learning Application;Habit Tracking Application;Interactive Shopping Cart;Personal Productivity Dashboard;Personal Workspace Application
Weather Data Dashboard;Public API Explorer;Interactive Data Visualization Studio;Multi-Source Information Dashboard;Real-Time Search Interface;Interactive Canvas Game;Image Processing Playground;Offline-First Notes Application;Modular Component Library;Multi-Service Data Dashboard
Command-Line Task Manager;File Organization Utility;CSV and JSON Data Converter;Automated Report Generator;REST API for Product Management;Database-Backed Contact Manager;Tested Shopping Cart Service;Secure Form Processing Application;Web Performance Diagnostics Toolkit;Professional REST API and Client Application
Personal Learning Management System;Workflow Automation Designer;AI-Assisted Document Analysis Application;Interactive Code Review Dashboard;Project Management Application;Customer Relationship Management System;E-Commerce Management Platform;Developer Productivity Toolkit;AI-Powered Knowledge Management Application;Professional Application Engineering Portfolio""".split("\n")
CAP = {10:"Level 1 Capstone",20:"Level 2 Capstone",30:"Level 3 Capstone",40:"Level 4 Capstone",50:"Level 5 Capstone",60:"Final Capstone"}
# runtime per project
def runtime(n,title):
    if 41<=n<=47 or n==50: return "node"
    if n in (53,59): return "browser+optional-ai"
    if n in (31,32,34,40): return "browser+external-api"
    return "browser"
OBJ = """Foundations|Variable value explorer;Data type inspector;String manipulation laboratory;Template literal builder;Mathematical expression evaluator;Type conversion explorer;Equality comparison laboratory;Logical operator explorer;Conditional decision tree;Switch statement visualizer;For-loop execution explorer;While-loop visualizer;Nested-loop pattern builder;Function argument explorer;Function return-value visualizer
Data and Language Behavior|Array operation explorer;Array indexing visualizer;Array sorting laboratory;Array search explorer;map transformation visualizer;filter selection visualizer;reduce accumulator explorer;Data pipeline builder;Object property inspector;Nested object explorer;Reference versus value laboratory;Shallow versus deep copy explorer;Destructuring visualizer;Spread and rest explorer;Optional chaining laboratory;Set operations explorer;Map collection visualizer;Scope chain explorer;Closure visualizer;Hoisting and temporal dead zone explorer
Browser Development|DOM tree inspector;CSS selector explorer;Element creation laboratory;DOM update visualizer;Event listener laboratory;Event propagation visualizer;Event delegation explorer;Form data inspector;Input validation laboratory;Application state visualizer;State-to-interface rendering explorer;Local storage inspector;JSON serialization laboratory;IndexedDB data explorer;Dynamic list rendering laboratory;Search and filter interface;Pagination explorer;Component lifecycle model;Accessible interaction laboratory;Responsive application preview
Advanced JavaScript|Call stack visualizer;Callback execution explorer;Promise state visualizer;Promise chaining laboratory;Async/await execution explorer;Event loop laboratory;Microtask and task queue explorer;Promise combinator explorer;Fetch request inspector;HTTP response explorer;JSON response validator;Network failure simulator;Request cancellation laboratory;Retry and backoff explorer;Prototype chain visualizer;Class instance explorer;Composition laboratory;Iterator visualizer;Generator execution explorer;Module dependency graph
Professional Engineering|Canvas coordinate explorer;Animation frame visualizer;Web Worker communication explorer;File processing laboratory;Offline cache explorer;Git commit history visualizer;Git branch and merge laboratory;npm dependency graph;Node.js runtime explorer;REST API route builder;Request-response lifecycle visualizer;Middleware execution explorer;Database query explorer;Unit test assertion laboratory;Integration test explorer;Mock and fixture laboratory;Test coverage explorer;Regression investigation studio;Input sanitization laboratory;Cross-site scripting prevention explorer;Performance measurement laboratory;Memory and reference explorer;Application architecture designer;AI-generated code verification laboratory;Production readiness assessment""".split("\n")
WS = ["Learning Roadmap","JavaScript Playground","Guided Exercise Studio","JavaScript Execution Visualizer","Data Engineering Laboratory","DOM and Events Laboratory","Application State Studio","Asynchronous JavaScript Laboratory","API Engineering Studio","Application Build Studio","Debugging Detective Laboratory","Testing and Quality Studio","Professional Development Laboratory","AI Engineering Studio","Portfolio and Capstone Studio"]
levels=[]; lessons=[]; modules=[]; projects=[]
n=0
for li,(short,full,color) in enumerate(LEVELS):
    L=li+1
    lv={"id":f"L{L}","number":L,"title":full,"shortTitle":short,"slug":f"level-{L:02d}-{slug(short)}","color":color,"modules":[],"projects":[]}
    for mi in range(5):
        M=li*5+mi+1
        mt, ls = MODULES[M-1].split("|")
        mod={"id":f"M{M:02d}","number":M,"level":L,"title":mt,"slug":f"module-{M:02d}-{slug(mt)}","lessons":[]}
        for t in ls.split(";"):
            n+=1
            s=SLUG_OVERRIDE.get(n, slug(t))
            lessons.append({"id":f"lesson-{n:03d}","number":n,"title":t,"slug":f"lesson-{n:03d}-{s}","module":mod["id"],"level":L,
              "path":f"curriculum/{lv['slug']}/{mod['slug']}/lesson-{n:03d}-{s}","status":"not-built","version":"0.0.0"})
            mod["lessons"].append(f"lesson-{n:03d}")
        modules.append(mod); lv["modules"].append(mod["id"])
    for pi,t in enumerate(PROJECTS[li].split(";")):
        P=li*10+pi+1
        projects.append({"id":f"project-{P:02d}","number":P,"title":t,"capstone":CAP.get(P),"level":L,"slug":f"project-{P:02d}-{slug(t)}",
          "path":f"projects/project-{P:02d}-{slug(t)}","runtime":runtime(P,t),"status":"not-built","version":"0.0.0"})
        lv["projects"].append(f"project-{P:02d}")
    levels.append(lv)
objs=[]; k=0
for grp in OBJ:
    g, items = grp.split("|")
    for t in items.split(";"):
        k+=1; objs.append({"id":f"object-{k:03d}","number":k,"title":t[0].upper()+t[1:],"group":g,"slug":f"{k:03d}-{slug(t)}","status":"not-built"})
assert len(lessons)==150 and len(projects)==60 and len(objs)==100, (len(lessons),len(projects),len(objs))
ws=[{"id":f"workspace-{i+1:02d}","number":i+1,"title":t,"status":"not-built"} for i,t in enumerate(WS)]
out={"schema":"jspa-curriculum/1","product":"JavaScript Professional Engineering Academy","version":"0.1.0","levels":levels,"modules":modules,"lessons":lessons,"projects":projects,"learningObjects":objs,"workspaces":ws}
json.dump(out, open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..', 'manifest', 'curriculum.json'),'w'), indent=1)
print(len(lessons), len(modules), len(projects), len(objs), len(ws))
