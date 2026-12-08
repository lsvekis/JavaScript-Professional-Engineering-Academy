const process = academy.process();
const steps = ["install", "lint", "test", "build"];
process.stdout.write("Pipeline: ");
steps.forEach((step, i) => process.stdout.write(step + (i < steps.length - 1 ? " → " : "\n")));
process.stderr.write("warning: 1 test skipped\n");
process.stdout.write("done\n");
