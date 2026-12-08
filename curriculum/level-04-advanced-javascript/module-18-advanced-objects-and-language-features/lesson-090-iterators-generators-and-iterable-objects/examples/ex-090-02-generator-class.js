class Playlist {
  #songs;
  constructor(...songs) { this.#songs = songs; }
  *[Symbol.iterator]() {
    for (const song of this.#songs) yield song;
  }
  *shuffleFrom(start) {
    for (let i = 0; i < this.#songs.length; i++) yield this.#songs[(start + i) % this.#songs.length];
  }
}
const list = new Playlist("Intro", "Theme", "Outro");
for (const s of list) console.log("play " + s);
console.log([...list.shuffleFrom(1)].join(" > "));
const [first, ...rest] = list;
console.log(first, rest);
