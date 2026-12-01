const names = ["Ada", "Alan", "Grace", "Linus", "Margaret", "Barbara", "Ken", "Dennis", "Anita", "Radia"];
// state = { q: "", page: 1 }, page size 3.
// render(): search names (case-insensitive), clamp page, show the page in
//   #list, #status "Page P of N (T results)", disable Prev/Next at the ends.
// Typing in #q sets q and resets page to 1. Prev/Next change page.
// Click Next twice, then type "a" and click Next once; log #status.
