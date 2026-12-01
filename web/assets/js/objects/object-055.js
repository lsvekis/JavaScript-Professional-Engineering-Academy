// Learning object 055: Responsive application preview. Runs a small complete app in the sandboxed preview at phone,
// tablet and desktop widths.
import { mountDomLab } from "./dom-lab.js";
export function mount(host, cfg) { return mountDomLab(host, cfg, { widths: [["Phone 360px", 360], ["Tablet 768px", 768], ["Full width", null]] }); }
