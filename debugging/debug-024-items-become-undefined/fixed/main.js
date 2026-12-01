const createItem = (name) => ({ name: name });
const item = createItem("Mug");
console.log(`Item: ${item?.name}`);
