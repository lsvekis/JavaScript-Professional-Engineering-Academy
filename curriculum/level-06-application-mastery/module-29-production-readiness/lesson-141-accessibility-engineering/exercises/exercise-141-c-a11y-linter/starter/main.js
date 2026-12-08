// lint(root) returns an array of "<rule>: <detail>" strings, in this rule order:
//   img-alt:        "<img> missing alt" for each img without an alt attribute (alt="" is allowed for decoration)
//   label:          "#<id>" for each input with no <label for>, no aria-label and no aria-labelledby
//   button-name:    "button <n>" (1-based among buttons) for each button with no text and no aria-label
//   link-text:      "<text>" for each link whose trimmed text is "click here", "here" or "more" (any case)
//   heading-order:  "h<a> -> h<b>" when a heading level jumps by more than one (compare each heading to the previous)
//   tabindex:       "<tag> tabindex=<n>" for each element with a tabindex greater than 0
for (const p of lint(document)) console.log(p);
