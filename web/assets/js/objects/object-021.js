// Learning object 021: filter callback visualizer. Records each call of the callback; the other array methods can be compared with the method buttons.
import { mountCallbacks } from "./callback-object.js";
export function mount(host, cfg) { return mountCallbacks(host, cfg, "filter"); }
