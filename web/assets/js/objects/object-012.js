// Learning object 012: a traced program you can edit and step through. Programs come from resources/learning-objects.json.
import { mountTrace } from "./trace-object.js";
export function mount(host, cfg) { return mountTrace(host, cfg, "console.log(\"Edit me\");\n"); }
