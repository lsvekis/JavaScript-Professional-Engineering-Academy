function firstTag(post) {
  return post.tags?.[0] ?? "untagged";
}
console.log(firstTag({ tags: ["news", "js"] }));
console.log(firstTag({}));
