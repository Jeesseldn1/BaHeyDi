import { t as version } from "./version.mjs";
import { n as PuzzleNotFoundError } from "./errors.mjs";
import { F as secretOf, b as frozen, g as defined, o as TransactionType } from "./parts.mjs";
import { a as chainSymbol, d as transactionExplorerUrl, n as addressExplorerUrl, t as Chain } from "./chains.mjs";
import { t as Status } from "./status.mjs";
import { n as closestPuzzle } from "./suggest.mjs";
import { n as filterPuzzles, t as countOf } from "./utils2.mjs";
import { t as verify } from "./verify2.mjs";
//#region src/core/puzzle.ts
const NO_TRANSACTIONS = Object.freeze([]);
const NO_ASSET_LINKS = Object.freeze([]);
const NO_STAGES = Object.freeze([]);
const NO_HINTS = Object.freeze([]);
const ASSET_ROOT = `https://raw.githubusercontent.com/agntn/puzzles/v${version}`;
function assetUrlOf(path) {
	return `${ASSET_ROOT}/${path.split("/").map(encodeURIComponent).join("/")}`;
}
function assetLink(kind, file, directory) {
	const path = `${directory}/${file}`;
	return {
		kind,
		file,
		path,
		url: assetUrlOf(path)
	};
}
function imageLink(file, path, url) {
	return file === void 0 || path === void 0 || url === void 0 ? [] : [{
		kind: "puzzle",
		file,
		path,
		url
	}];
}
const SOLVE_TIME_UNITS = [
	[31536e3, "y"],
	[2592e3, "mo"],
	[86400, "d"],
	[3600, "h"],
	[60, "m"]
];
var Puzzle = class {
	status() {
		return Status.Unsolved;
	}
	pubkey() {}
	key() {}
	prize() {}
	currency() {}
	solvedAt() {}
	solveTime() {}
	preGenesis() {
		return false;
	}
	transactions() {
		return NO_TRANSACTIONS;
	}
	solver() {}
	assets() {}
	stages() {
		return NO_STAGES;
	}
	hints() {
		return NO_HINTS;
	}
	collection() {
		const id = this.id();
		return id.split("/", 1)[0] ?? id;
	}
	name() {
		const id = this.id();
		return id.includes("/") ? id.slice(id.indexOf("/") + 1) : "";
	}
	keyData() {
		return this.key()?.data();
	}
	prizeCurrency() {
		return this.currency() ?? chainSymbol(this.chain());
	}
	hasPubkey() {
		return this.pubkey() !== void 0;
	}
	hasPrivateKey() {
		return secretOf(this.keyData()) !== void 0;
	}
	hasDerivedKey() {
		return this.keyData()?.derived === true && this.hasPrivateKey();
	}
	async balance(options = {}) {
		const { lookupBalance } = await import("./providers.mjs");
		return lookupBalance(this, options);
	}
	keyRange() {
		const bits = this.keyData()?.bits;
		if (bits === void 0 || bits < 1 || bits > 256) return;
		const width = BigInt(bits);
		return [1n << width - 1n, (1n << width) - 1n];
	}
	transaction(type) {
		return this.transactions().find((item) => item.tx_type === type);
	}
	fundingTransaction() {
		return this.transaction(TransactionType.Funding);
	}
	claimTransaction() {
		return this.transaction(TransactionType.Claim);
	}
	formattedSolveTime() {
		const seconds = this.solveTime();
		if (seconds === void 0) return;
		let remaining = seconds;
		const parts = [];
		for (const [unit, suffix] of SOLVE_TIME_UNITS) {
			const count = Math.floor(remaining / unit);
			remaining %= unit;
			if (count > 0) parts.push(`${count}${suffix}`);
		}
		return parts.length === 0 ? `${seconds}s` : parts.join(" ");
	}
	assetPath() {
		const file = this.assets()?.puzzle;
		return file === void 0 ? void 0 : `assets/${this.collection()}/${file}`;
	}
	assetUrl() {
		const path = this.assetPath();
		return path === void 0 ? void 0 : assetUrlOf(path);
	}
	assetLinks() {
		const assets = this.assets();
		const directory = `assets/${this.collection()}`;
		const links = assets === void 0 ? [] : [
			...imageLink(assets.puzzle, this.assetPath(), this.assetUrl()),
			...(assets.hints ?? []).map((hint) => assetLink("hint", hint, directory)),
			...assets.solution === void 0 ? [] : [assetLink("solution", assets.solution, directory)]
		];
		for (const { file } of this.stages().flatMap((item) => item.artifacts)) {
			const link = file === void 0 ? void 0 : assetLink("artifact", file, directory);
			if (link !== void 0 && !links.some((other) => other.path === link.path)) links.push(link);
		}
		return links.length === 0 ? NO_ASSET_LINKS : frozen(links);
	}
	explorerUrl() {
		return addressExplorerUrl(this.chain(), this.address().value);
	}
	claimExplorerUrl() {
		const txid = this.claimTransaction()?.txid;
		return txid === void 0 ? void 0 : transactionExplorerUrl(this.chain(), txid);
	}
	toJSON() {
		const transactions = this.transactions();
		const hints = this.hints();
		const stages = this.stages();
		const record = defined({
			id: this.id(),
			chain: this.chain(),
			address: this.address(),
			status: this.status(),
			pubkey: this.pubkey(),
			key: this.keyData(),
			prize: this.prize(),
			currency: this.currency(),
			start_date: this.startedAt(),
			solve_date: this.solvedAt(),
			solve_time: this.solveTime(),
			pre_genesis: this.preGenesis() ? true : void 0,
			source_url: this.sourceUrl(),
			transactions: transactions.length === 0 ? void 0 : transactions,
			solver: this.solver(),
			assets: this.assets(),
			stages: stages.length === 0 ? void 0 : stages,
			hints: hints.length === 0 ? void 0 : hints
		});
		return frozen(record);
	}
};
var BitcoinPuzzle = class extends Puzzle {
	chain() {
		return Chain.Bitcoin;
	}
};
var BitcoinCashPuzzle = class extends Puzzle {
	chain() {
		return Chain.BitcoinCash;
	}
};
var EthereumPuzzle = class extends Puzzle {
	chain() {
		return Chain.Ethereum;
	}
};
var LitecoinPuzzle = class extends Puzzle {
	chain() {
		return Chain.Litecoin;
	}
};
var DecredPuzzle = class extends Puzzle {
	chain() {
		return Chain.Decred;
	}
};
var ArweavePuzzle = class extends Puzzle {
	chain() {
		return Chain.Arweave;
	}
};
var MoneroPuzzle = class extends Puzzle {
	chain() {
		return Chain.Monero;
	}
};
var SpecPuzzle = class extends Puzzle {
	#chain;
	#spec;
	constructor(chain, spec) {
		super();
		this.#chain = chain;
		this.#spec = frozen(spec);
	}
	id() {
		return this.#spec.id;
	}
	chain() {
		return this.#chain;
	}
	address() {
		return this.#spec.address;
	}
	sourceUrl() {
		return this.#spec.sourceUrl;
	}
	startedAt() {
		return this.#spec.startedAt;
	}
	status() {
		return this.#spec.status ?? Status.Unsolved;
	}
	pubkey() {
		return this.#spec.pubkey;
	}
	key() {
		return this.#spec.key;
	}
	prize() {
		return this.#spec.prize;
	}
	currency() {
		return this.#spec.currency;
	}
	solvedAt() {
		return this.#spec.solvedAt;
	}
	solveTime() {
		return this.#spec.solveTime;
	}
	preGenesis() {
		return this.#spec.preGenesis ?? false;
	}
	transactions() {
		return this.#spec.transactions ?? NO_TRANSACTIONS;
	}
	solver() {
		return this.#spec.solver;
	}
	assets() {
		return this.#spec.assets;
	}
	stages() {
		return this.#spec.stages ?? NO_STAGES;
	}
	hints() {
		return this.#spec.hints ?? NO_HINTS;
	}
};
function bitcoinPuzzle(spec) {
	return new SpecPuzzle(Chain.Bitcoin, spec);
}
function bitcoinCashPuzzle(spec) {
	return new SpecPuzzle(Chain.BitcoinCash, spec);
}
function ethereumPuzzle(spec) {
	return new SpecPuzzle(Chain.Ethereum, spec);
}
function litecoinPuzzle(spec) {
	return new SpecPuzzle(Chain.Litecoin, spec);
}
function decredPuzzle(spec) {
	return new SpecPuzzle(Chain.Decred, spec);
}
function arweavePuzzle(spec) {
	return new SpecPuzzle(Chain.Arweave, spec);
}
function moneroPuzzle(spec) {
	return new SpecPuzzle(Chain.Monero, spec);
}
//#endregion
//#region src/core/collection.ts
var Collection = class {
	author;
	hints;
	key;
	#byId;
	#puzzles;
	constructor(key, author, puzzles, hints = []) {
		this.key = key;
		this.author = frozen(author);
		this.hints = frozen(hints);
		this.#puzzles = Object.freeze([...puzzles]);
		this.#byId = new Map(this.#puzzles.map((puzzle) => [puzzle.id(), puzzle]));
	}
	#resolveId(query) {
		return this.idFor(query) ?? String(query);
	}
	all() {
		return this.#puzzles;
	}
	get(query) {
		const id = this.idFor(query);
		return id === void 0 ? void 0 : this.#byId.get(id);
	}
	require(query) {
		return this.requireId(this.#resolveId(query));
	}
	requireId(id) {
		const puzzle = this.#byId.get(id);
		if (puzzle === void 0) throw new PuzzleNotFoundError(id, this.#shape(id));
		return puzzle;
	}
	#shape(id) {
		const example = this.#puzzles[0];
		if (example === void 0) return `Collection ${this.key} holds no puzzles`;
		const shape = `Collection ${this.key} holds ${countOf(this.#puzzles.length, "puzzle")}, for example ${example.id()}`;
		const slash = id.indexOf("/");
		const guess = closestPuzzle(slash === -1 ? id : id.slice(slash + 1), this.#puzzles);
		return guess === void 0 ? shape : `Did you mean ${guess}? ${shape}`;
	}
	async balance(query, options = {}) {
		return this.require(query).balance(options);
	}
	async balanceById(id, options = {}) {
		return this.requireId(id).balance(options);
	}
	async verify(query) {
		return this.verifyById(this.#resolveId(query));
	}
	async verifyById(id) {
		return verify(this.requireId(id));
	}
	hintsFor(query) {
		return this.hintsById(this.#resolveId(query));
	}
	hintsById(id) {
		return frozen([...this.hints, ...this.requireId(id).hints()]);
	}
	solved() {
		return filterPuzzles(this.#puzzles, { status: Status.Solved });
	}
	unsolved() {
		return filterPuzzles(this.#puzzles, { status: Status.Unsolved });
	}
	withPubkey() {
		return filterPuzzles(this.#puzzles, { withPubkey: true });
	}
	count() {
		return this.#puzzles.length;
	}
	solvedCount() {
		return this.solved().length;
	}
	unsolvedCount() {
		return this.unsolved().length;
	}
};
const PUZZLE_NUMBER = /^(?:0|[1-9]\d*)$/;
var NamedCollection = class extends Collection {
	idFor(query) {
		if (typeof query !== "string") return;
		return query.includes("/") ? query : `${this.key}/${query}`;
	}
};
var NumericCollection = class extends Collection {
	idFor(query) {
		const number = typeof query === "string" ? this.#numberOf(query) : query;
		return typeof number === "number" && Number.isSafeInteger(number) && number >= 0 ? `${this.key}/${number}` : void 0;
	}
	#numberOf(query) {
		const prefix = `${this.key}/`;
		const digits = query.startsWith(prefix) ? query.slice(prefix.length) : query;
		return PUZZLE_NUMBER.test(digits) ? Number(digits) : void 0;
	}
};
var SingletonCollection = class extends Collection {
	constructor(key, author, puzzles, hints) {
		super(key, author, puzzles, hints);
		const only = this.all()[0];
		if (this.count() !== 1 || only?.id() !== key) throw new TypeError(`Singleton collection ${key} must contain exactly its canonical puzzle`);
	}
	idFor(query) {
		return query === void 0 || query === "" || query === this.key ? this.key : void 0;
	}
};
//#endregion
export { ethereumPuzzle as _, ArweavePuzzle as a, DecredPuzzle as c, MoneroPuzzle as d, Puzzle as f, decredPuzzle as g, bitcoinPuzzle as h, SingletonCollection as i, EthereumPuzzle as l, bitcoinCashPuzzle as m, NamedCollection as n, BitcoinCashPuzzle as o, arweavePuzzle as p, NumericCollection as r, BitcoinPuzzle as s, Collection as t, LitecoinPuzzle as u, litecoinPuzzle as v, moneroPuzzle as y };
