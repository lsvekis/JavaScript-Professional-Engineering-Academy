const MODE = "development";
function save(record) {
  if (MODE !== "production") console.log("[dev] saving", record);
  return { ...record, saved: true };
}
console.log(save({ id: 1 }));
