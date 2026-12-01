function normalizeOptions(options = {}) {
  return {
    pageSize: options.pageSize ?? 20,
    query: options.query ?? "",
    showArchived: options.showArchived ?? false
  };
}
console.log(normalizeOptions({ pageSize: 0, query: null }));
