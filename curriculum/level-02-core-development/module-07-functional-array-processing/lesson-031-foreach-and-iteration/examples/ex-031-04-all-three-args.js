const steps = ["cart", "address", "payment"];
steps.forEach((step, i, all) => {
  const last = i === all.length - 1;
  console.log(step + (last ? " (final)" : " →"));
});
