const licences = [
  { id: "MIT", permissive: true, patentGrant: false, shareAlike: false },
  { id: "Apache-2.0", permissive: true, patentGrant: true, shareAlike: false },
  { id: "GPL-3.0", permissive: false, patentGrant: true, shareAlike: true }
];
function suggest({ wantShareAlike, wantPatentGrant }) {
  return licences.filter((l) => l.shareAlike === wantShareAlike && (!wantPatentGrant || l.patentGrant)).map((l) => l.id);
}
console.log("simple, permissive:", suggest({ wantShareAlike: false, wantPatentGrant: false }));
console.log("permissive + patents:", suggest({ wantShareAlike: false, wantPatentGrant: true }));
console.log("changes must stay open:", suggest({ wantShareAlike: true, wantPatentGrant: false }));
