const process = academy.process({ env: { MAINTENANCE: "false" } });
if (process.env.MAINTENANCE) console.log("Site is in maintenance mode");
else console.log("Site is open");
