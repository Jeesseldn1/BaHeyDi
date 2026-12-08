import { t as InvalidArgumentError } from "./errors.mjs";
import { S as toJson, a as formatBalance } from "./utils2.mjs";
import { d as requirePuzzle, m as selectPuzzles } from "./dataset2.mjs";
import { a as apiKeyVariables, t as BalanceError } from "./balance.mjs";
import { i as printLine, n as oneLine, t as jsonArg } from "./output.mjs";
import { n as filterQuery, r as hasFilter, t as filterArgs } from "./filters.mjs";
import { defineCommand } from "citty";
import { setTimeout } from "node:timers/promises";
//#region src/commands/balance.ts
const pause = 250;
function formatRow(row) {
	return row.error === void 0 ? `OK\t${row.puzzle.id()}\t${formatBalance(row.balance)}` : `FAIL\t${row.puzzle.id()}\t${oneLine(row.error)}`;
}
function jsonRow(row) {
	return row.error === void 0 ? {
		id: row.puzzle.id(),
		chain: row.balance.chain,
		confirmed: row.balance.confirmed,
		unconfirmed: row.balance.unconfirmed,
		decimals: row.balance.decimals
	} : {
		id: row.puzzle.id(),
		chain: row.puzzle.chain(),
		error: row.error
	};
}
function optionsFor(puzzle, apiKey) {
	const variable = apiKeyVariables[puzzle.chain()];
	return { apiKey: apiKey ?? (variable === void 0 ? void 0 : process.env[variable]) };
}
async function lookUp(puzzles, apiKey, report) {
	const rows = [];
	for (const [index, puzzle] of puzzles.entries()) {
		if (index > 0) await setTimeout(pause);
		let row;
		try {
			row = {
				puzzle,
				balance: await puzzle.balance(optionsFor(puzzle, apiKey))
			};
		} catch (error) {
			if (!(error instanceof BalanceError)) throw error;
			row = {
				puzzle,
				error: error.message
			};
		}
		rows.push(row);
		report(row);
	}
	return rows;
}
var balance_default = defineCommand({
	meta: {
		name: "balance",
		description: "Fetch the balance of one puzzle, or of every puzzle the filters pick"
	},
	args: {
		id: {
			type: "positional",
			required: false,
			description: "Puzzle identifier"
		},
		collection: {
			type: "string",
			description: "Filter by collection key, for example b1000"
		},
		...filterArgs,
		"api-key": {
			type: "string",
			description: "Provider API key; Ethereum falls back to ETHERSCAN_API_KEY, Bitcoin Cash to BLOCKCHAIR_API_KEY"
		},
		...jsonArg
	},
	async run({ args }) {
		const apiKey = args["api-key"];
		const filtered = hasFilter(args);
		if (args.id !== void 0 && filtered) throw new InvalidArgumentError("id", "pass a puzzle identifier or filters, not both");
		if (args.id !== void 0) {
			const puzzle = await requirePuzzle(args.id);
			const balance = await puzzle.balance(optionsFor(puzzle, apiKey));
			printLine(args.json ? toJson(balance) : `${puzzle.id()}: ${formatBalance(balance)}`);
			return;
		}
		if (!filtered) throw new InvalidArgumentError("id", "pass a puzzle identifier or a filter such as --status");
		const rows = await lookUp(await selectPuzzles(filterQuery(args)), apiKey, (row) => {
			if (!args.json) printLine(formatRow(row));
		});
		if (args.json) printLine(toJson(rows.map((row) => jsonRow(row))));
		if (rows.some((row) => row.error !== void 0)) process.exitCode = 1;
	}
});
//#endregion
export { balance_default as default };
