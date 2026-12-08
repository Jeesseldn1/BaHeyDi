import { t as InvalidArgumentError } from "./errors.mjs";
import { S as toJson, u as formatPuzzle } from "./utils2.mjs";
import { m as selectPuzzles } from "./dataset2.mjs";
import { i as printLine, t as jsonArg } from "./output.mjs";
import { n as filterQuery, t as filterArgs } from "./filters.mjs";
import { defineCommand } from "citty";
//#region src/commands/list.ts
function count(argument, value, minimum) {
	if (value === void 0) return;
	const parsed = /^\d+$/u.test(value) ? Number(value) : NaN;
	if (!Number.isSafeInteger(parsed) || parsed < minimum) throw new InvalidArgumentError(argument, `expected an integer of ${minimum} or more`);
	return parsed;
}
var list_default = defineCommand({
	meta: {
		name: "list",
		description: "List puzzles, optionally filtered by collection, address, chain and status"
	},
	args: {
		collection: {
			type: "positional",
			required: false,
			description: "Collection key, for example b1000"
		},
		...filterArgs,
		limit: {
			type: "string",
			description: "Print at most this many puzzles (default: every match)"
		},
		offset: {
			type: "string",
			description: "Skip this many matching puzzles (default 0)"
		},
		...jsonArg
	},
	async run({ args }) {
		const offset = count("offset", args.offset, 0) ?? 0;
		const limit = count("limit", args.limit, 1);
		const puzzles = (await selectPuzzles(filterQuery(args))).slice(offset, limit === void 0 ? void 0 : offset + limit);
		if (args.json) {
			printLine(toJson(puzzles));
			return;
		}
		for (const puzzle of puzzles) printLine(formatPuzzle(puzzle));
	}
});
//#endregion
export { list_default as default };
