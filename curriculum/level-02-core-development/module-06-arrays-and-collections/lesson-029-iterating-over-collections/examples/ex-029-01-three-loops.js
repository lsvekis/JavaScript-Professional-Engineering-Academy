const colours = ["red", "green"];
for (let i = 0; i < colours.length; i++) console.log("for:", colours[i]);
for (const c of colours) console.log("of:", c);
colours.forEach((c) => console.log("forEach:", c));
