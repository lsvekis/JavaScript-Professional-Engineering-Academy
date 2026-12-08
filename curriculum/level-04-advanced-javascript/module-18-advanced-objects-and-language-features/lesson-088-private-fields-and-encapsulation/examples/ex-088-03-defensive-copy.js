class Playlist {
  #songs = [];
  add(title) { if (this.#songs.length >= 3) throw new Error("Playlist is full"); this.#songs.push(title); }
  get leakySongs() { return this.#songs; }
  get songs() { return [...this.#songs]; }
}
const p = new Playlist();
p.add("Intro"); p.add("Theme");
p.songs.push("Hacked 1");
console.log(p.songs.length);
p.leakySongs.push("Hacked 2", "Hacked 3");
console.log(p.songs.length, p.songs.join(", "));
