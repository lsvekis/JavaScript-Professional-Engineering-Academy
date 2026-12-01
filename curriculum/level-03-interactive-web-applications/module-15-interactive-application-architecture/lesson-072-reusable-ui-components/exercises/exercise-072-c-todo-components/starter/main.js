// TodoItem(todo, { onToggle }) -> li with a checkbox (checked = todo.done)
//   and the text; changing the checkbox calls onToggle(todo.id)
// TodoList(todos, { onToggle }) -> ul of TodoItem
// App: state = [{id:1,text:"Read",done:false},{id:2,text:"Cook",done:false}]
//   render() replaces #app's content with TodoList(state, { onToggle })
//   onToggle flips done and re-renders.
// Click the second checkbox, then log the done flags joined with ",".
