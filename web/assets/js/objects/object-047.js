// Learning object 047: Local storage inspector. Runs storage programs in the sandboxed preview, shows every stored
// key and value, and simulates a reload by running the program again with the stored data.
import { mountDomLab } from "./dom-lab.js";
export function mount(host, cfg) { return mountDomLab(host, cfg, { storage: true }); }
