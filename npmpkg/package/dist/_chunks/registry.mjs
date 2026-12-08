import { a as UnknownCollectionError } from "./errors.mjs";
import { t as closestKey } from "./suggest.mjs";
//#region src/collections/index.ts
const builtins = [
	{
		key: "80-bit",
		load: () => import("../collections/80-bit.mjs").then((m) => m.eightyBit)
	},
	{
		key: "arweave",
		load: () => import("../collections/arweave.mjs").then((m) => m.arweave)
	},
	{
		key: "b1000",
		load: () => import("../collections/b1000.mjs").then((m) => m.b1000)
	},
	{
		key: "ballet",
		load: () => import("../collections/ballet.mjs").then((m) => m.ballet)
	},
	{
		key: "bitaps",
		load: () => import("../collections/bitaps.mjs").then((m) => m.bitaps)
	},
	{
		key: "bitimage",
		load: () => import("../collections/bitimage.mjs").then((m) => m.bitimage)
	},
	{
		key: "book-quiz",
		load: () => import("../collections/book-quiz.mjs").then((m) => m.bookQuiz)
	},
	{
		key: "brave-new-world",
		load: () => import("../collections/brave-new-world.mjs").then((m) => m.braveNewWorld)
	},
	{
		key: "coin-artist",
		load: () => import("../collections/coin-artist.mjs").then((m) => m.coinArtist)
	},
	{
		key: "dug",
		load: () => import("../collections/dug.mjs").then((m) => m.dug)
	},
	{
		key: "genesis",
		load: () => import("../collections/genesis.mjs").then((m) => m.genesis)
	},
	{
		key: "gsmg",
		load: () => import("../collections/gsmg.mjs").then((m) => m.gsmg)
	},
	{
		key: "hash-collision",
		load: () => import("../collections/hash-collision.mjs").then((m) => m.hashCollision)
	},
	{
		key: "iamabananaamaa",
		load: () => import("../collections/iamabananaamaa.mjs").then((m) => m.iAmABananaAmaa)
	},
	{
		key: "ledger-donjon",
		load: () => import("../collections/ledger-donjon.mjs").then((m) => m.ledgerDonjon)
	},
	{
		key: "luckylurker",
		load: () => import("../collections/luckylurker.mjs").then((m) => m.luckyLurker)
	},
	{
		key: "mineshop",
		load: () => import("../collections/mineshop.mjs").then((m) => m.mineshop)
	},
	{
		key: "mini",
		load: () => import("../collections/mini.mjs").then((m) => m.mini)
	},
	{
		key: "movie-enigma",
		load: () => import("../collections/movie-enigma.mjs").then((m) => m.movieEnigma)
	},
	{
		key: "path-to-greatness",
		load: () => import("../collections/path-to-greatness.mjs").then((m) => m.pathToGreatness)
	},
	{
		key: "picture-puzzle",
		load: () => import("../collections/picture-puzzle.mjs").then((m) => m.picturePuzzle)
	},
	{
		key: "quizchain",
		load: () => import("../collections/quizchain.mjs").then((m) => m.quizchain)
	},
	{
		key: "rushwallet",
		load: () => import("../collections/rushwallet.mjs").then((m) => m.rushwallet)
	},
	{
		key: "satoshi-birthday-quiz",
		load: () => import("../collections/satoshi-birthday-quiz.mjs").then((m) => m.satoshiBirthdayQuiz)
	},
	{
		key: "teikhos",
		load: () => import("../collections/teikhos.mjs").then((m) => m.teikhos)
	},
	{
		key: "warp",
		load: () => import("../collections/warp.mjs").then((m) => m.warp)
	},
	{
		key: "wealth-in-poetry",
		load: () => import("../collections/wealth-in-poetry.mjs").then((m) => m.wealthInPoetry)
	},
	{
		key: "wickex",
		load: () => import("../collections/wickex.mjs").then((m) => m.wickex)
	},
	{
		key: "zden",
		load: () => import("../collections/zden.mjs").then((m) => m.zden)
	}
];
//#endregion
//#region src/core/registry.ts
const aliases = /* @__PURE__ */ new Map([
	["peter_todd", "hash-collision"],
	["warpwallet", "warp"],
	["book_quiz", "book-quiz"],
	["brave_new_world", "brave-new-world"],
	["coin_artist", "coin-artist"],
	["hash_collision", "hash-collision"],
	["ledger_donjon", "ledger-donjon"],
	["movie_enigma", "movie-enigma"],
	["picture_puzzle", "picture-puzzle"],
	["satoshi_birthday_quiz", "satoshi-birthday-quiz"]
]);
let entries;
let snapshot;
const pending = /* @__PURE__ */ new Map();
function table() {
	entries ??= new Map(builtins.map((entry) => [entry.key, entry]));
	return entries;
}
function canonical(name) {
	return aliases.get(name) ?? name;
}
function isEntry(value) {
	return "load" in value && typeof value.load === "function";
}
function load(entry) {
	if (entry.instance !== void 0) return Promise.resolve(entry.instance);
	const cached = pending.get(entry.key);
	if (cached !== void 0) return cached;
	const promise = Promise.resolve().then(() => entry.load());
	if (table().get(entry.key) === entry) {
		pending.set(entry.key, promise);
		promise.catch(() => {
			if (pending.get(entry.key) === promise) pending.delete(entry.key);
		});
	}
	return promise;
}
function registerCollection(collection) {
	const entry = isEntry(collection) ? collection : {
		key: collection.key,
		instance: collection,
		load: () => Promise.resolve(collection)
	};
	if (entry.instance !== void 0 && table().get(entry.key)?.instance === entry.instance) return;
	table().set(entry.key, entry);
	pending.delete(entry.key);
	snapshot = void 0;
}
function collectionKeys() {
	return [...table().keys()];
}
function hasCollection(name) {
	return table().has(canonical(name));
}
async function getCollection(name) {
	const entry = table().get(canonical(name));
	return entry === void 0 ? void 0 : load(entry);
}
async function requireCollection(name) {
	const collection = await getCollection(name);
	if (collection === void 0) throw new UnknownCollectionError(name, knownCollections(name));
	return collection;
}
function knownCollections(miss) {
	const keys = collectionKeys();
	const known = `Known collections: ${keys.join(", ")}`;
	const guess = typeof miss === "string" ? closestKey(miss, keys) : void 0;
	return guess === void 0 ? known : `Did you mean ${guess}? ${known}`;
}
async function collections() {
	const pending = snapshot ??= (async () => {
		const queued = [...table().values()];
		const loaded = [];
		for (const entry of queued) loaded.push(await load(entry));
		return Object.freeze(loaded);
	})();
	try {
		return await pending;
	} catch (error) {
		if (snapshot === pending) snapshot = void 0;
		throw error;
	}
}
//#endregion
export { knownCollections as a, builtins as c, hasCollection as i, collections as n, registerCollection as o, getCollection as r, requireCollection as s, collectionKeys as t };
