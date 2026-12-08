import { t as InvalidArgumentError } from "./errors.mjs";
import { t as Status } from "./status.mjs";
import { a as apiKeyVariables } from "./balance.mjs";
//#region src/tool-operations.ts
const MAX_LIST_LIMIT = 500;
const DEFAULT_LIST_LIMIT = 50;
const facts = {
	tools: {
		stats: {
			name: "puzzles_stats",
			title: "Puzzle Statistics",
			description: "Report totals, status counts, and prize sums across every puzzle collection.",
			promptSnippet: "Use puzzles_stats for dataset-wide crypto puzzle and bounty totals.",
			promptGuidelines: ["Call it before listing puzzles to know how large the dataset is."],
			openWorld: false
		},
		collections: {
			name: "puzzles_collections",
			title: "Puzzle Collections",
			description: "List every puzzle collection with its author and its puzzle count per status.",
			promptSnippet: "Use puzzles_collections to learn which collections exist before listing puzzles.",
			promptGuidelines: ["A collection key is the first segment of a puzzle identifier, for example b1000 in b1000/90."],
			openWorld: false
		},
		authors: {
			name: "puzzles_authors",
			title: "Puzzle Authors",
			description: "List every puzzle author with its kind, the collections it published and its puzzle count.",
			promptSnippet: "Use puzzles_authors to learn who published which collections.",
			promptGuidelines: ["An author key is kebab-case, for example peter-todd; a collection key also resolves to its author."],
			openWorld: false
		},
		author: {
			name: "puzzles_author",
			title: "Show Author",
			description: "Show one author's record: name, kind, aliases, collections, profiles, addresses and the sourced facts public pages state about them.",
			promptSnippet: "Use puzzles_author for who is behind a collection and what public sources say about them, with the page that says it.",
			promptGuidelines: ["A fact is one sentence a public page states, with that page as its source; it is not a verified biography.", "A pseudonymous author is recorded under the handle; the record does not name the person behind it."],
			openWorld: false
		},
		solvers: {
			name: "puzzles_solvers",
			title: "Puzzle Solvers",
			description: "List every named puzzle solver with its kind, the puzzles credited to it and the collections it also published.",
			promptSnippet: "Use puzzles_solvers to learn who solved which puzzles.",
			promptGuidelines: ["A solver key is kebab-case, for example retired-coder; a puzzle identifier also resolves to its solver.", "A solver known only by the address the prize went to has no key and is not listed."],
			openWorld: false
		},
		solver: {
			name: "puzzles_solver",
			title: "Show Solver",
			description: "Show one solver's record: name, kind, every solve with its date and prize, profiles, addresses and the sourced facts public pages state about them.",
			promptSnippet: "Use puzzles_solver for who solved a puzzle, what else they solved, and what public sources say about them, with the page that says it.",
			promptGuidelines: ["A fact is one sentence a public page states, with that page as its source; it is not a verified biography.", "A pseudonymous solver is recorded under the handle; the record does not name the person behind it."],
			openWorld: false
		},
		show: {
			name: "puzzles_show",
			title: "Show Puzzle",
			description: "Show one puzzle's address, status, key material, hints, and explorer links.",
			promptSnippet: "Use puzzles_show to inspect a single puzzle by identifier.",
			promptGuidelines: ["Identifiers are collection/name, for example b1000/90, or gsmg."],
			openWorld: false
		},
		hints: {
			name: "puzzles_hints",
			title: "Puzzle Hints",
			description: "List a puzzle's own and inherited hints with sources, optional confirmations, separately labeled published answers, and hint files.",
			promptSnippet: "Use puzzles_hints for what the author or the community said about a puzzle before searching for its key.",
			promptGuidelines: [
				"An official hint comes from the puzzle's author; a community hint comes from anyone else and may be wrong.",
				"The source is the published hint. An optional confirmation links to an archive or another publication of that same hint, not general information about the puzzle.",
				"An answer records a published response to one hint, not a verified puzzle solution or key."
			],
			openWorld: false
		},
		stages: {
			name: "puzzles_stages",
			title: "Puzzle Stages",
			description: "List the stages of a puzzle that runs in several, in the author's order: what each one shows, the pages and files the author published for it, the repository copies, and the published answer when somebody solved it.",
			promptSnippet: "Use puzzles_stages to walk a multi-stage puzzle step by step and see which steps already have a public answer.",
			promptGuidelines: ["A stage's about line describes it and never gives its answer; the answer, when there is one, carries its own source and date.", "A stage without an answer is not proven unsolvable, only unsolved in public as far as the record knows."],
			openWorld: false
		},
		list: {
			name: "puzzles_list",
			title: "List Puzzles",
			description: "List puzzles filtered by target address, collection, chain, status, and public key availability, in dataset order. When a next offset is returned, pass it as offset with the same filters to continue.",
			promptSnippet: "Use puzzles_list to browse puzzles by collection, chain or status, or to find the puzzle an address belongs to.",
			promptGuidelines: [
				"Prefer a collection, chain or status filter over listing everything.",
				"Almost every puzzle is on Bitcoin, so a chain filter is the way to find the few that are not.",
				"Given an address, pass it as address instead of listing the dataset and reading every row. An empty result means no puzzle pays to it, unless the answer names a puzzle the other filters left out.",
				"Follow the next offset with the same filters instead of raising limit and repeating earlier rows."
			],
			openWorld: false
		},
		verify: {
			name: "puzzles_verify",
			title: "Verify Puzzle Key",
			description: "Check that a puzzle's recorded key material derives its stored address.",
			promptSnippet: "Use puzzles_verify to confirm recorded key material before trusting it.",
			promptGuidelines: ["An expected failure is a result, not an error."],
			openWorld: false
		},
		balance: {
			name: "puzzles_balance",
			title: "Puzzle Balance",
			description: "Fetch the current on-chain balance of a puzzle address.",
			promptSnippet: "Use puzzles_balance for the live balance of a puzzle address.",
			promptGuidelines: [
				"This call reaches a public block explorer.",
				"Ethereum reads Blockscout, or Etherscan once apiKey or ETHERSCAN_API_KEY holds its key.",
				"It counts the chain's own coin, so a prize paid in a token such as DAI is not in it."
			],
			openWorld: true
		}
	},
	parameters: {
		id: {
			minLength: 1,
			maxLength: 100,
			description: "Universal puzzle identifier, for example b1000/90 or gsmg"
		},
		address: {
			minLength: 1,
			maxLength: 128,
			description: "The puzzle paying to this address. Case only matters where the chain says it does, so an EIP-55 Ethereum address and an uppercased bech32 one both resolve"
		},
		chain: { description: "Only puzzles on one blockchain" },
		collection: {
			minLength: 1,
			maxLength: 50,
			description: "Collection key, for example b1000"
		},
		author: {
			minLength: 1,
			maxLength: 50,
			description: "Author key, for example peter-todd, or a collection key such as hash-collision"
		},
		solver: {
			minLength: 1,
			maxLength: 100,
			description: "Solver key, for example retired-coder, or a puzzle identifier such as b1000/135"
		},
		status: { description: "Lifecycle status: unsolved, solved, claimed (prize taken, key unpublished), swept (taken after the public key leaked), or expired (the author took it back)" },
		withPubkey: { description: "Only puzzles with a known public key" },
		limit: {
			minimum: 1,
			maximum: 500,
			description: `Maximum puzzles to return (default 50)`
		},
		offset: {
			minimum: 0,
			maximum: Number.MAX_SAFE_INTEGER,
			description: "Number of matching puzzles to skip (default 0). Use the returned next offset."
		},
		apiKey: {
			maxLength: 200,
			description: "Provider API key; Ethereum falls back to ETHERSCAN_API_KEY, Bitcoin Cash to BLOCKCHAIR_API_KEY"
		}
	},
	chains: [
		"arweave",
		"bitcoin",
		"bitcoincash",
		"decred",
		"ethereum",
		"litecoin",
		"monero"
	],
	statuses: Object.values(Status)
};
const toolArguments = {
	stats: [],
	collections: [],
	authors: [],
	author: ["key"],
	solvers: [],
	solver: ["key"],
	show: ["id"],
	hints: ["id"],
	stages: ["id"],
	list: [
		"address",
		"chain",
		"collection",
		"limit",
		"offset",
		"status",
		"withPubkey"
	],
	verify: ["id"],
	balance: ["id", "apiKey"]
};
function text(value, details) {
	return {
		content: [{
			type: "text",
			text: value
		}],
		details
	};
}
function assertLength(argument, value, limits) {
	const minimum = limits.minLength ?? 0;
	if (typeof value !== "string" || value.length < minimum || limits.maxLength !== void 0 && value.length > limits.maxLength) throw new InvalidArgumentError(argument, `expected ${minimum} to ${limits.maxLength ?? "any"} characters`);
	return value;
}
function assertLimit(value) {
	if (value === void 0) return 50;
	const { minimum, maximum } = facts.parameters.limit;
	if (!Number.isSafeInteger(value) || value < minimum || value > maximum) throw new InvalidArgumentError("limit", `expected an integer from ${minimum} to ${maximum}`);
	return value;
}
function assertArguments(tool, params) {
	const known = toolArguments[tool];
	if (known.length === 0) return;
	if (typeof params !== "object" || params === null || Array.isArray(params)) throw new InvalidArgumentError("arguments", "expected an object");
	const unknown = Object.keys(params).find((key) => !known.includes(key));
	if (unknown !== void 0) throw new InvalidArgumentError("arguments", `unknown property ${JSON.stringify(unknown)}, expected one of ${known.join(", ")}`);
}
function assertOffset(value) {
	if (value === void 0) return 0;
	const { minimum, maximum } = facts.parameters.offset;
	if (!Number.isSafeInteger(value) || value < minimum || value > maximum) throw new InvalidArgumentError("offset", `expected an integer from ${minimum} to ${maximum}`);
	return value;
}
let core;
function loadCore() {
	return core ??= (async () => {
		return {
			dataset: await import("./dataset.mjs"),
			registry: await import("./registry2.mjs"),
			utils: await import("./utils.mjs")
		};
	})();
}
async function statsTool() {
	const { dataset: { stats, dataVersion }, registry: { collectionKeys }, utils: { countOf, formatPrizeTotals } } = await loadCore();
	const [result, version] = await Promise.all([stats(), dataVersion()]);
	return text([
		`Total: ${countOf(result.total, "puzzle")} in ${countOf(collectionKeys().length, "collection")}`,
		`Solved: ${result.solved}  Unsolved: ${result.unsolved}  Claimed: ${result.claimed}  Swept: ${result.swept}  Expired: ${result.expired}`,
		`With public key: ${result.with_pubkey}`,
		`Total prize: ${formatPrizeTotals(result.total_prize)}`,
		`Unsolved prize: ${formatPrizeTotals(result.unsolved_prize)}`,
		`Data version: ${version}`
	].join("\n"), {
		...result,
		data_version: version
	});
}
async function collectionsTool() {
	const { dataset: { collectionSummaries }, utils: { formatCollection } } = await loadCore();
	const summaries = await collectionSummaries();
	return text(summaries.map(formatCollection).join("\n"), { collections: summaries });
}
async function authorsTool() {
	const { dataset: { authors }, utils: { formatAuthor } } = await loadCore();
	const entries = await authors();
	return text(entries.map(formatAuthor).join("\n"), { authors: entries });
}
async function authorTool(key) {
	const { dataset: { getAuthor, requireAuthor }, registry: { getCollection }, utils: { formatAuthorRecord } } = await loadCore();
	const wanted = assertLength("key", key, facts.parameters.author);
	const entry = await requireAuthor((await getAuthor(wanted) === void 0 ? await getCollection(wanted) : void 0)?.author.key ?? wanted);
	return text(formatAuthorRecord(entry), { author: entry });
}
async function solversTool() {
	const { dataset: { solvers }, utils: { formatSolver } } = await loadCore();
	const entries = await solvers();
	return text(entries.map(formatSolver).join("\n"), { solvers: entries });
}
async function solverTool(key) {
	const { dataset: { requireSolver, resolveSolverKey }, utils: { formatSolverRecord } } = await loadCore();
	const entry = await requireSolver(await resolveSolverKey(assertLength("key", key, facts.parameters.solver)));
	return text(formatSolverRecord(entry), { solver: entry });
}
async function showTool(id) {
	const { dataset: { requirePuzzle }, registry: { requireCollection }, utils: { formatPuzzleRecord } } = await loadCore();
	const puzzle = await requirePuzzle(assertLength("id", id, facts.parameters.id));
	const collection = await requireCollection(puzzle.collection());
	return text(formatPuzzleRecord(puzzle, collection.hints), {
		puzzle,
		hints: collection.hintsById(puzzle.id())
	});
}
async function stagesTool(id) {
	const { dataset: { requirePuzzle }, utils: { formatStageReport } } = await loadCore();
	const puzzle = await requirePuzzle(assertLength("id", id, facts.parameters.id));
	return text(formatStageReport(puzzle).join("\n"), {
		id: puzzle.id(),
		stages: puzzle.stages()
	});
}
async function hintsTool(id) {
	const { dataset: { requirePuzzle }, registry: { requireCollection }, utils: { formatHintReport, hintAssets } } = await loadCore();
	const puzzle = await requirePuzzle(assertLength("id", id, facts.parameters.id));
	const collection = await requireCollection(puzzle.collection());
	return text(formatHintReport(puzzle, collection.hints).join("\n"), {
		id: puzzle.id(),
		hints: collection.hintsById(puzzle.id()),
		hintAssets: hintAssets(puzzle)
	});
}
async function outsideFilters(query) {
	const { dataset: { selectPuzzles }, registry: { requireCollection } } = await loadCore();
	const expected = {
		collection: query.collection === void 0 ? void 0 : (await requireCollection(query.collection)).key,
		chain: query.chain,
		status: query.status
	};
	const lines = [];
	const outside = [];
	for (const puzzle of await selectPuzzles({ address: query.address })) {
		const actual = {
			collection: puzzle.collection(),
			chain: puzzle.chain(),
			status: puzzle.status()
		};
		const reasons = Object.entries(expected).filter(([filter, value]) => value !== void 0 && actual[filter] !== value).map(([filter, value]) => [filter, `its ${filter} is ${actual[filter]} (not ${value})`]);
		if (query.withPubkey === true && !puzzle.hasPubkey()) reasons.push(["withPubkey", "it has no public key recorded"]);
		lines.push(`${puzzle.id()} pays to this address, but ${reasons.map(([, reason]) => reason).join(" and ")}.`);
		outside.push({
			id: puzzle.id(),
			filters: reasons.map(([filter]) => filter)
		});
	}
	return {
		lines,
		outside
	};
}
async function listQuery(params) {
	const { utils: { parseStatus, requireChain } } = await loadCore();
	return {
		address: params.address === void 0 ? void 0 : assertLength("address", params.address, facts.parameters.address),
		chain: requireChain(params.chain),
		collection: params.collection === void 0 ? void 0 : assertLength("collection", params.collection, facts.parameters.collection),
		status: parseStatus(params.status),
		withPubkey: params.withPubkey
	};
}
async function listTool(params) {
	const { dataset: { selectPuzzles }, utils: { formatPuzzle } } = await loadCore();
	assertArguments("list", params);
	const limit = assertLimit(params.limit);
	const offset = assertOffset(params.offset);
	const query = await listQuery(params);
	const filtered = await selectPuzzles(query);
	const page = filtered.slice(offset, offset + limit);
	const end = offset + page.length;
	const count = filtered.length > page.length ? `${page.length} of ${filtered.length}` : `${filtered.length}`;
	const position = offset === 0 ? "" : ` (offset ${offset})`;
	const body = page.length === 0 ? "(none)" : page.map((puzzle) => formatPuzzle(puzzle)).join("\n");
	const lines = [`${count} matching puzzles${position}:`, body];
	const more = end < filtered.length;
	if (more) lines.push(`Next page: offset=${end}. Keep the same filters.`);
	const { lines: notes, outside } = filtered.length === 0 && query.address !== void 0 ? await outsideFilters(query) : {
		lines: [],
		outside: []
	};
	return text([...lines, ...notes].join("\n"), {
		matched: filtered.length,
		returned: page.length,
		offset,
		...more ? { nextOffset: end } : {},
		ids: page.map((puzzle) => puzzle.id()),
		...outside.length > 0 ? { outside } : {}
	});
}
async function verifyTool(id) {
	const { dataset: { requirePuzzle } } = await loadCore();
	const puzzle = await requirePuzzle(assertLength("id", id, facts.parameters.id));
	const { verify } = await import("./verify.mjs");
	const result = await verify(puzzle);
	return text(result.verified ? `${result.id}: verified, derives ${result.derivedAddress}` : result.unavailable ? `${result.id}: unverifiable (${result.error})` : `${result.id}: not verified (${result.error})`, { ...result });
}
async function balanceTool(id, apiKey) {
	const { dataset: { requirePuzzle }, utils: { formatBalance } } = await loadCore();
	const puzzle = await requirePuzzle(assertLength("id", id, facts.parameters.id));
	const key = apiKey === void 0 ? void 0 : assertLength("apiKey", apiKey, facts.parameters.apiKey);
	const variable = apiKeyVariables[puzzle.chain()];
	const balance = await puzzle.balance({ apiKey: key ?? (variable === void 0 ? void 0 : globalThis.process?.env[variable]) });
	return text(`${puzzle.id()}: ${formatBalance(balance)}`, {
		id: puzzle.id(),
		chain: balance.chain,
		confirmed: balance.confirmed.toString(),
		unconfirmed: balance.unconfirmed.toString(),
		decimals: balance.decimals
	});
}
//#endregion
export { verifyTool as _, authorsTool as a, facts as c, showTool as d, solverTool as f, toolArguments as g, statsTool as h, authorTool as i, hintsTool as l, stagesTool as m, MAX_LIST_LIMIT as n, balanceTool as o, solversTool as p, assertArguments as r, collectionsTool as s, DEFAULT_LIST_LIMIT as t, listTool as u };
