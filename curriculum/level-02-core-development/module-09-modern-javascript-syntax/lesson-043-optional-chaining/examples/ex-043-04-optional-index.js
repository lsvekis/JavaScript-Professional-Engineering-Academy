const responses = [{ items: ["a", "b"] }, { items: null }];
console.log(responses[0].items?.[0]);
console.log(responses[1].items?.[0]);
console.log(responses[5]?.items);
