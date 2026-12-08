//#region src/core/parts.ts
const AddressKind = {
	P2PKH: "p2pkh",
	P2SH: "p2sh",
	P2WPKH: "p2wpkh",
	P2WSH: "p2wsh",
	Standard: "standard"
};
const PubkeyFormat = {
	Compressed: "compressed",
	Uncompressed: "uncompressed"
};
const TransactionType = {
	Claim: "claim",
	Decrease: "decrease",
	Funding: "funding",
	Increase: "increase",
	PubkeyReveal: "pubkey_reveal",
	Sweep: "sweep"
};
const PartyKind = {
	Organization: "organization",
	Person: "person"
};
const HintKind = {
	Community: "community",
	Official: "official"
};
function secretOf(key) {
	if (key === void 0) return;
	return hexSecret(key) ?? wifSecret(key) ?? seedSecret(key) ?? miniSecret(key);
}
function hexSecret(key) {
	return key.hex === void 0 ? void 0 : {
		kind: "hex",
		hex: key.hex
	};
}
function wifSecret(key) {
	if (key.wif?.decrypted !== void 0) return {
		kind: "wif",
		wif: key.wif.decrypted
	};
	if (key.wif?.encrypted !== void 0) return {
		kind: "encrypted",
		encrypted: key.wif.encrypted
	};
}
function seedSecret(key) {
	if (key.seed?.phrase === void 0) return;
	return {
		kind: "seed",
		phrase: key.seed.phrase,
		path: key.seed.path,
		passphrase: key.seed.entropy?.passphrase
	};
}
function miniSecret(key) {
	return key.mini === void 0 ? void 0 : {
		kind: "mini",
		mini: key.mini
	};
}
function defined(value) {
	return Object.fromEntries(Object.entries(value).filter(([, item]) => item !== void 0));
}
function frozen(value) {
	const seen = /* @__PURE__ */ new WeakSet();
	const walk = (item) => {
		if (typeof item !== "object" || item === null || seen.has(item)) return;
		seen.add(item);
		Object.freeze(item);
		for (const nested of Object.values(item)) walk(nested);
	};
	walk(value);
	return value;
}
function address(kind, value, hash160) {
	return defined({
		value,
		kind,
		hash160
	});
}
function p2pkh(value, hash160) {
	return address(AddressKind.P2PKH, value, hash160);
}
function p2wpkh(value, hash160) {
	return address(AddressKind.P2WPKH, value, hash160);
}
function p2wsh(value) {
	return address(AddressKind.P2WSH, value);
}
function p2sh(value, hash160, redeemScript) {
	return defined({
		value,
		kind: AddressKind.P2SH,
		hash160,
		redeem_script: redeemScript
	});
}
function standard(value, hash160) {
	return address(AddressKind.Standard, value, hash160);
}
function redeemScript(hash, script) {
	return {
		hash,
		script
	};
}
function compressed(value) {
	return {
		value,
		format: PubkeyFormat.Compressed
	};
}
function uncompressed(value) {
	return {
		value,
		format: PubkeyFormat.Uncompressed
	};
}
var Key = class Key {
	#data;
	constructor(data = {}) {
		this.#data = frozen(data);
	}
	#with(patch) {
		return new Key({
			...this.#data,
			...patch
		});
	}
	hex(value, bits) {
		return this.#with(defined({
			hex: value,
			bits
		}));
	}
	bits(value) {
		return this.#with({ bits: value });
	}
	wif(decrypted) {
		return this.#with({ wif: {
			...this.#data.wif,
			decrypted
		} });
	}
	encrypted(payload, options = {}) {
		return this.#with({ wif: defined({
			...this.#data.wif,
			encrypted: payload,
			...options
		}) });
	}
	passphrase(value) {
		return this.#with({ wif: {
			...this.#data.wif,
			passphrase: value
		} });
	}
	salt(value) {
		return this.#with({ wif: {
			...this.#data.wif,
			salt: value
		} });
	}
	seed(phrase, path) {
		return this.#with({ seed: defined({
			...this.#data.seed,
			phrase,
			path
		}) });
	}
	path(value) {
		return this.#with({ seed: {
			...this.#data.seed,
			path: value
		} });
	}
	xpub(value) {
		return this.#with({ seed: {
			...this.#data.seed,
			xpub: value
		} });
	}
	entropy(hash, source, passphrase) {
		return this.#with({ seed: {
			...this.#data.seed,
			entropy: defined({
				hash,
				source,
				passphrase
			})
		} });
	}
	derived() {
		return this.#with({ derived: true });
	}
	mini(value) {
		return this.#with({ mini: value });
	}
	shares(threshold, total, published) {
		return this.#with({ shares: {
			threshold,
			total,
			shares: published
		} });
	}
	data() {
		return this.#data;
	}
};
function hex(value, bits) {
	return new Key().hex(value, bits);
}
function bits(value) {
	return new Key().bits(value);
}
function wif(decrypted) {
	return new Key().wif(decrypted);
}
function encryptedWif(payload, options = {}) {
	return new Key().encrypted(payload, options);
}
function passphrase(value) {
	return new Key().passphrase(value);
}
function seed(phrase, path) {
	return new Key().seed(phrase, path);
}
function derivation(path) {
	return new Key().path(path);
}
function mini(value) {
	return new Key().mini(value);
}
function shares(threshold, total, published) {
	return new Key().shares(threshold, total, published);
}
function share(index, data) {
	return {
		index,
		data
	};
}
function source(url, description) {
	return defined({
		url,
		description
	});
}
function transaction(tx_type, txid, date, amount) {
	return {
		tx_type,
		txid,
		date,
		amount
	};
}
function funding(txid, date, amount) {
	return transaction(TransactionType.Funding, txid, date, amount);
}
function increase(txid, date, amount) {
	return transaction(TransactionType.Increase, txid, date, amount);
}
function decrease(txid, date, amount) {
	return transaction(TransactionType.Decrease, txid, date, amount);
}
function pubkeyReveal(txid, date, amount) {
	return transaction(TransactionType.PubkeyReveal, txid, date, amount);
}
function claim(txid, date, amount) {
	return transaction(TransactionType.Claim, txid, date, amount);
}
function sweep(txid, date, amount) {
	return transaction(TransactionType.Sweep, txid, date, amount);
}
function profile(name, url) {
	return {
		name,
		url
	};
}
function fact(text, source, options = {}) {
	return defined({
		text,
		source,
		date: options.date
	});
}
function party(name, options = {}) {
	return defined({
		key: options.key,
		kind: options.kind,
		name,
		aliases: options.aliases,
		about: options.about,
		addresses: options.addresses,
		profiles: options.profiles,
		facts: options.facts
	});
}
function assets(options) {
	return defined({
		puzzle: options.puzzle,
		solution: options.solution,
		hints: options.hints,
		source_url: options.sourceUrl
	});
}
function artifact(name, url, file) {
	return defined({
		name,
		url,
		file
	});
}
function stage(name, about, artifacts, solution) {
	return defined({
		name,
		about,
		artifacts,
		answer: solution
	});
}
function confirmation(url, description) {
	return defined({
		url,
		description
	});
}
function answer(text, source, options = {}) {
	return defined({
		text,
		source,
		date: options.date
	});
}
function hint(kind, text, source, confirmation, options) {
	return defined({
		kind,
		text,
		source,
		confirmation,
		date: options.date,
		answer: options.answer
	});
}
function official(text, source, confirmation, options = {}) {
	return hint(HintKind.Official, text, source, confirmation, options);
}
function community(text, source, confirmation, options = {}) {
	return hint(HintKind.Community, text, source, confirmation, options);
}
//#endregion
export { party as A, stage as B, increase as C, p2sh as D, p2pkh as E, secretOf as F, sweep as H, seed as I, share as L, profile as M, pubkeyReveal as N, p2wpkh as O, redeemScript as P, shares as R, hex as S, official as T, uncompressed as U, standard as V, wif as W, derivation as _, PubkeyFormat as a, frozen as b, artifact as c, claim as d, community as f, defined as g, decrease as h, PartyKind as i, passphrase as j, p2wsh as k, assets as l, confirmation as m, HintKind as n, TransactionType as o, compressed as p, Key as r, answer as s, AddressKind as t, bits as u, encryptedWif as v, mini as w, funding as x, fact as y, source as z };
