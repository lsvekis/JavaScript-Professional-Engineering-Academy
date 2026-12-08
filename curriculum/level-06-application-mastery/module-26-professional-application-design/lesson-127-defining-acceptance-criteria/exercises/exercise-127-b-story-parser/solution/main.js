function parseStory(text) {
  const m = text.trim().match(/^As an? (.+?), I want (.+?)(?:, so that (.+?))?\.?$/i);
  return m ? { who: m[1], what: m[2], why: m[3] ?? null } : null;
}
console.log(JSON.stringify(parseStory("As a member, I want to rate a class, so that instructors get feedback.")));
console.log(JSON.stringify(parseStory("As an owner, I want a weekly summary")));
console.log(JSON.stringify(parseStory("Add a ratings table")));
