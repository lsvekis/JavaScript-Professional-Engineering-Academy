// reducer(state, action): "add" appends action.text (trimmed, ignored if empty),
//   "remove" deletes by index. State shape: { items: [] }
// createStore(reducer, initial) with get, dispatch, subscribe
// Views: #list (li per item) and #summary ("N items")
// The form dispatches "add". Add "Milk", "  ", "Eggs", then dispatch
// { type: "remove", index: 0 } and log the list text and summary.
