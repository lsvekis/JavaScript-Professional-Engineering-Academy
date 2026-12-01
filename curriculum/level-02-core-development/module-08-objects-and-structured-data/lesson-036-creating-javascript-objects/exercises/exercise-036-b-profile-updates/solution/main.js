const profile = { name: "Linus", city: "Helsinki", phone: "555-0100" };
profile.city = "Portland";
profile.email = "linus@example.com";
delete profile.phone;
console.log(profile);
