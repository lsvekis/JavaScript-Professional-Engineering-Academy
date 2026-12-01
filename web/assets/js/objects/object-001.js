// Learning object 001: Variable value explorer. Values come from a real traced run of the learner's code.
import { mountStepper } from "../components/stepper.js";
export function mount(host, cfg) {
  const code = cfg.code || 'let score = 10;\nconst bonus = 5;\nscore = score + bonus;\nlet message = "Score: " + score;\nconsole.log(message);\n';
  const s = mountStepper(host, { code, label: "Program to explore", compact: false });
  s.run();
  return s;
}
