// parseStory(text) returns { who, what, why } or null when the text is not "As a/an ..., I want ..." form.
//   why is null when there is no ", so that ..." part. A trailing full stop is removed.
console.log(JSON.stringify(parseStory("As a member, I want to rate a class, so that instructors get feedback.")));
console.log(JSON.stringify(parseStory("As an owner, I want a weekly summary")));
console.log(JSON.stringify(parseStory("Add a ratings table")));
