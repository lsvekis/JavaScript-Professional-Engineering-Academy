// Build startApp(root, storage):
//  config: key "habits:v1"
//  logic:  toggle(habits, id) -> new array with done flipped;
//          progress(habits) -> "2/3 done"
//  persistence: load (JSON, [] on error) and save via the storage passed in
//  view: a ul of buttons (one per habit, text "✓ Name" or "○ Name",
//        aria-pressed) and a p with progress; one delegated click listener
//  start: if nothing is saved, use [{id:1,name:"Walk"},{id:2,name:"Read"},
//        {id:3,name:"Water"}] all not done.
// Run with localStorage, click Walk and Water, log the p text and the
// saved JSON's length (number of habits).
