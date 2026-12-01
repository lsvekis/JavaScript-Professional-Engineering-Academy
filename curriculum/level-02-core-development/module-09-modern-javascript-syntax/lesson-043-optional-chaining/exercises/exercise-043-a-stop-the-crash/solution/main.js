const users = [{ name: "Ada", manager: { name: "Grace" } }, { name: "Alan" }];
for (const u of users) {
  console.log(`${u.name} reports to ${u.manager?.name ?? "nobody"}`);
}
