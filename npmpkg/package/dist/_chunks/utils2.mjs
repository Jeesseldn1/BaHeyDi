import { t as InvalidArgumentError } from "./errors.mjs";
import { F as secretOf } from "./parts.mjs";
import { a as chainSymbol, l as parseChain, o as chains, u as sameAddress } from "./chains.mjs";
import { t as Status } from "./status.mjs";
//#region src/core/utils.ts
function toJson(value, compact = false) {
	return JSON.stringify(value, (_key, item) => typeof item === "bigint" ? item.toString() : item, compact ? void 0 : 2);
}
let amounts;
function decimal(amount) {
	amounts ??= new Intl.NumberFormat("en-US", {
		maximumFractionDigits: 20,
		useGrouping: false
	});
	return amounts.format(amount);
}
function formatPrize(prize, currency) {
	return prize === void 0 ? "-" : `${decimal(prize)} ${currency}`;
}
function formatBalance(balance) {
	return `${balance.totalAmount()} ${chainSymbol(balance.chain)}`;
}
function prizeTotals(puzzles) {
	const sums = {};
	for (const puzzle of puzzles) {
		const prize = puzzle.prize();
		if (prize === void 0) continue;
		const [whole = "0", fraction = ""] = decimal(prize).split(".");
		const sum = sums[puzzle.prizeCurrency()] ??= {
			units: 0n,
			places: 0
		};
		const places = Math.max(sum.places, fraction.length);
		sum.units = sum.units * 10n ** BigInt(places - sum.places) + BigInt(whole + fraction.padEnd(places, "0"));
		sum.places = places;
	}
	return Object.fromEntries(Object.entries(sums).map(([currency, { units, places }]) => [currency, Number(`${units}e-${places}`)]));
}
function statusCounts(puzzles) {
	const counts = {
		claimed: 0,
		expired: 0,
		solved: 0,
		swept: 0,
		unsolved: 0
	};
	for (const puzzle of puzzles) counts[puzzle.status()] += 1;
	return counts;
}
function formatPrizeTotals(totals) {
	const entries = Object.entries(totals);
	return entries.length === 0 ? "-" : entries.map(([currency, amount]) => `${decimal(amount)} ${currency}`).join(", ");
}
function formatPuzzle(puzzle) {
	return `${puzzle.id()}\t${puzzle.status()}\t${formatPrize(puzzle.prize(), puzzle.prizeCurrency())}\t${puzzle.address().value}`;
}
function field(label, value, format = String) {
	return value === void 0 ? [] : [`${label}: ${format(value)}`];
}
function formatSecret(secret, derived) {
	if (secret === void 0) return "unknown";
	const [value, kind] = secretParts(secret);
	return `${value} (${kind}${derived ? ", derived from the published recipe" : ""})`;
}
function secretParts(secret) {
	switch (secret.kind) {
		case "hex": return [secret.hex, "hex"];
		case "wif": return [secret.wif, "wif"];
		case "encrypted": return [secret.encrypted, "bip38"];
		case "seed": return [secret.phrase, "seed phrase"];
		case "mini": return [secret.mini, "mini"];
	}
}
function wifLines(key, secret) {
	const wif = key.wif ?? {};
	return [
		...field("wif", secret === "wif" ? void 0 : wif.decrypted),
		...field("encrypted wif", secret === "encrypted" ? void 0 : wif.encrypted, bip38),
		...field("passphrase", wif.passphrase),
		...field("salt", wif.salt),
		...field("mini key", secret === "mini" ? void 0 : key.mini)
	];
}
function bip38(payload) {
	return `${payload} (bip38)`;
}
function withNote(value, note) {
	return note === void 0 ? value : `${value} (${note})`;
}
function formatEntropy(entropy) {
	const source = entropy.source ?? {};
	const from = source.url === void 0 ? "" : ` from ${source.url}`;
	return withNote(`${entropy.hash}${from}`, source.description);
}
function formatPassphrase(passphrase) {
	return passphrase === "Required" ? "required" : passphrase.Known;
}
function formatShares(shares) {
	const published = shares.shares.map((share) => `${share.index} "${share.data}"`);
	return `${published.length} of ${shares.total} published, ${shares.threshold} needed: ${published.join("; ")}`;
}
function seedLines(key, secret) {
	const seed = key.seed ?? {};
	const entropy = seed.entropy;
	return [
		...field("seed phrase", secret === "seed" ? void 0 : seed.phrase),
		...field("derivation path", seed.path),
		...field("xpub", seed.xpub),
		...field("entropy", entropy, formatEntropy),
		...field("seed passphrase", entropy?.passphrase, formatPassphrase),
		...field("shares", key.shares, formatShares)
	];
}
function keyLines(key) {
	const secret = secretOf(key);
	const lines = [`private key: ${formatSecret(secret, key?.derived === true)}`];
	const kind = secret?.kind;
	return key === void 0 ? lines : [
		...lines,
		...wifLines(key, kind),
		...seedLines(key, kind)
	];
}
function formatPubkey(pubkey) {
	return pubkey === void 0 ? "unknown" : `${pubkey.value} (${pubkey.format})`;
}
function formatRedeemScript(script) {
	return `${script.script} (hash ${script.hash})`;
}
function formatParty(party) {
	const profiles = (party.profiles ?? []).map((item) => `${item.name} ${item.url}`);
	return [
		party.key === void 0 ? party.name : `${party.name ?? party.key} (${party.key})`,
		...profiles,
		...party.addresses ?? []
	].filter((item) => item !== void 0).join(", ");
}
function formatSolved(date, duration) {
	return withNote(date, duration);
}
function countOf(count, noun) {
	return `${count} ${noun}${count === 1 ? "" : "s"}`;
}
function formatRange(range, bits) {
	const width = bits === void 0 ? "" : `, ${countOf(bits, "bit")}`;
	return `${range[0].toString(16)}..${range[1].toString(16)} (hex${width})`;
}
function formatTransactions(puzzle) {
	const currency = puzzle.prizeCurrency();
	const transactions = puzzle.transactions();
	return [`transactions: ${transactions.length}`, ...transactions.map((item) => `\t${item.tx_type}\t${item.date}\t${decimal(item.amount)} ${currency}\t${item.txid}`)];
}
function formatAssets(puzzle) {
	const assets = puzzle.assets();
	if (assets === void 0) return [];
	return [
		...field("asset", puzzle.assetUrl()),
		...formatHintAssets(hintAssets(puzzle)),
		...field("solution asset", puzzle.assetLinks().find((link) => link.kind === "solution")?.url),
		...field("asset source", assets.source_url)
	];
}
function formatStages(puzzle) {
	const stages = puzzle.stages();
	if (stages.length === 0) return [];
	const links = puzzle.assetLinks();
	const directory = `assets/${puzzle.collection()}`;
	return [`stages: ${stages.length}`, ...stages.flatMap((stage) => [
		`\t${stage.name}\t${stage.about}`,
		...stage.artifacts.map((item) => {
			const path = item.file === void 0 ? void 0 : `${directory}/${item.file}`;
			const copy = links.find((link) => link.path === path)?.url;
			return `\t\t${[
				item.name,
				item.url,
				...copy === void 0 ? [] : [copy]
			].join("	")}`;
		}),
		...stage.answer === void 0 ? [] : [`\t\t${formatAnswer(stage.answer)}`]
	])];
}
function hintAssets(puzzle) {
	return puzzle.assetLinks().filter((link) => link.kind === "hint");
}
function formatHintAssets(links) {
	return field("hint assets", links.length === 0 ? void 0 : links, (list) => list.map((link) => link.url).join(", "));
}
function formatConfirmation(confirmation) {
	return confirmation === void 0 ? "" : `\tconfirmation: ${withNote(confirmation.url, confirmation.description)}`;
}
function formatAnswer(published) {
	const date = published.date === void 0 ? "" : `\tanswer date: ${published.date}`;
	return `answer: ${published.text}\tanswer source: ${published.source}${date}`;
}
function formatHint(hint) {
	const answer = hint.answer === void 0 ? "" : `\t${formatAnswer(hint.answer)}`;
	return `\t${hint.kind}\t${hint.date ?? "-"}\t${hint.text}\tsource: ${hint.source}${formatConfirmation(hint.confirmation)}${answer}`;
}
function formatHints(label, hints) {
	return hints.length === 0 ? [] : [`${label}: ${hints.length}`, ...hints.map(formatHint)];
}
function formatHintBlocks(inherited, own) {
	return [...formatHints("collection hints", inherited), ...formatHints("hints", own)];
}
function formatHintReport(puzzle, inherited) {
	const own = puzzle.hints();
	const assets = hintAssets(puzzle);
	const header = [[inherited.length + own.length, "hint"], [assets.length, "hint asset"]].filter(([count]) => count > 0).map(([count, noun]) => countOf(count, noun)).join(", ");
	return [
		`${puzzle.id()}: ${header.length === 0 ? "no hints recorded" : header}`,
		...formatHintBlocks(inherited, own),
		...formatHintAssets(assets)
	];
}
function formatStageReport(puzzle) {
	const count = puzzle.stages().length;
	const header = count === 0 ? "no stages recorded" : countOf(count, "stage");
	return [`${puzzle.id()}: ${header}`, ...formatStages(puzzle)];
}
function formatPuzzleRecord(puzzle, inherited = []) {
	const address = puzzle.address();
	const key = puzzle.keyData();
	const bits = key?.bits;
	return [
		formatPuzzle(puzzle),
		`chain: ${puzzle.chain()}  address kind: ${address.kind}`,
		...field("hash160", address.hash160),
		...field("redeem script", address.redeem_script, formatRedeemScript),
		`public key: ${formatPubkey(puzzle.pubkey())}`,
		...keyLines(key),
		`started: ${puzzle.startedAt()}`,
		...field("solved", puzzle.solvedAt(), (date) => formatSolved(date, puzzle.formattedSolveTime())),
		...field("solver", puzzle.solver(), formatParty),
		...puzzle.preGenesis() ? ["pre-genesis: yes"] : [],
		...formatTransactions(puzzle),
		...field("claim", puzzle.claimExplorerUrl()),
		...formatAssets(puzzle),
		...formatStages(puzzle),
		...formatHintBlocks(inherited, puzzle.hints()),
		`explorer: ${puzzle.explorerUrl()}`,
		`source: ${puzzle.sourceUrl()}`,
		...field("key range", puzzle.keyRange(), (range) => formatRange(range, bits))
	].join("\n");
}
function statusCountLabels(summary) {
	return [
		`${summary.solved} solved`,
		`${summary.unsolved} unsolved`,
		...[
			Status.Claimed,
			Status.Swept,
			Status.Expired
		].filter((status) => summary[status] > 0).map((status) => `${summary[status]} ${status}`)
	];
}
function formatAuthor(entry) {
	const { author } = entry;
	const kind = author.kind === void 0 ? "" : ` (${author.kind})`;
	const collections = countOf(entry.collections.length, "collection");
	return `${entry.key}: ${author.name ?? "unknown"}${kind}, ${collections}: ${entry.collections.join(", ")}, ${countOf(entry.puzzles, "puzzle")}`;
}
function recordBlock(label, items, line) {
	return [`${label}: ${items?.length ?? 0}`, ...(items ?? []).map((item) => `\t${line(item)}`)];
}
function formatAuthorRecord(entry) {
	const { author } = entry;
	return [
		`${entry.key}\t${author.name ?? "unknown"}\t${author.kind ?? "kind unknown"}`,
		`collections: ${entry.collections.join(", ")} (${countOf(entry.puzzles, "puzzle")})`,
		...field("aliases", author.aliases, (aliases) => aliases.join(", ")),
		...field("about", author.about),
		...recordBlock("profiles", author.profiles, (link) => `${link.name}\t${link.url}`),
		...recordBlock("addresses", author.addresses, (address) => address),
		...recordBlock("facts", author.facts, (item) => `${item.date ?? "-"}\t${item.text}\tsource: ${item.source}`)
	].join("\n");
}
function formatSolver(entry) {
	const { solver } = entry;
	const kind = solver.kind === void 0 ? "" : ` (${solver.kind})`;
	const solves = countOf(entry.solves.length, "solve");
	const authored = entry.authored.length === 0 ? "" : `, author of ${entry.authored.join(", ")}`;
	return `${entry.key}: ${solver.name ?? "unknown"}${kind}, ${solves}: ${entry.solves.map((solve) => solve.id).join(", ")}${authored}`;
}
function formatSolverRecord(entry) {
	const { solver } = entry;
	return [
		`${entry.key}\t${solver.name ?? "unknown"}\t${solver.kind ?? "kind unknown"}`,
		...recordBlock("solves", entry.solves, (solve) => `${solve.id}\t${solve.status}\t${solve.solvedAt ?? "-"}\t${formatPrize(solve.prize, solve.currency)}`),
		...entry.authored.length === 0 ? [] : [`authored: ${entry.authored.join(", ")}`],
		...field("aliases", solver.aliases, (aliases) => aliases.join(", ")),
		...field("about", solver.about),
		...recordBlock("profiles", solver.profiles, (link) => `${link.name}\t${link.url}`),
		...recordBlock("addresses", solver.addresses, (address) => address),
		...recordBlock("facts", solver.facts, (item) => `${item.date ?? "-"}\t${item.text}\tsource: ${item.source}`)
	].join("\n");
}
function formatCollection(summary) {
	return `${summary.key}: ${countOf(summary.total, "puzzle")}, ${statusCountLabels(summary).join(", ")}, by ${summary.author ?? "unknown"}`;
}
function formatStats(result) {
	return [
		`Total: ${result.total}`,
		`Solved: ${result.solved}`,
		`Unsolved: ${result.unsolved}`,
		`Claimed: ${result.claimed}`,
		`Swept: ${result.swept}`,
		`Expired: ${result.expired}`,
		`With pubkey: ${result.with_pubkey}`
	];
}
function parseStatus(value) {
	if (value === void 0) return;
	const status = Object.values(Status).find((item) => item === value);
	if (status === void 0) throw new InvalidArgumentError("status", `expected one of ${Object.values(Status).join(", ")}`);
	return status;
}
function requireChain(value) {
	if (value === void 0) return;
	const chain = typeof value === "string" ? parseChain(value) : void 0;
	if (chain === void 0) throw new InvalidArgumentError("chain", `expected one of ${chains.join(", ")}`);
	return chain;
}
function addressMatches(puzzle, address) {
	return typeof address === "string" && sameAddress(puzzle.chain(), puzzle.address().value, address);
}
function filterPuzzles(puzzles, options) {
	return puzzles.filter((puzzle) => (options.address === void 0 || addressMatches(puzzle, options.address)) && (options.chain === void 0 || puzzle.chain() === options.chain) && (options.status === void 0 || puzzle.status() === options.status) && (options.withPubkey !== true || puzzle.hasPubkey()));
}
//#endregion
export { toJson as S, parseStatus as _, formatBalance as a, statusCountLabels as b, formatPrize as c, formatPuzzleRecord as d, formatSolver as f, hintAssets as g, formatStats as h, formatAuthorRecord as i, formatPrizeTotals as l, formatStageReport as m, filterPuzzles as n, formatCollection as o, formatSolverRecord as p, formatAuthor as r, formatHintReport as s, countOf as t, formatPuzzle as u, prizeTotals as v, statusCounts as x, requireChain as y };
