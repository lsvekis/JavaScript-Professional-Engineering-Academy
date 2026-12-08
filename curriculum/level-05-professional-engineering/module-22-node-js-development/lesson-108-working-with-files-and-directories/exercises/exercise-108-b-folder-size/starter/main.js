// folderSize(fs, dir) resolves to the total size in bytes of every file under dir, including subfolders.
const fs = academy.fs({ "site/index.html": "<h1>Hi</h1>", "site/css/main.css": "body{}", "site/js/app.js": "go();", "site/js/lib/x.js": "1" });
folderSize(fs, "site").then((n) => console.log("site:", n, "bytes"));
