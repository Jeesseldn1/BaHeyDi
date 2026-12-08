import { t as InvalidArgumentError } from "./errors.mjs";
import { S as toJson } from "./utils2.mjs";
import { t as verify } from "./verify2.mjs";
import { d as requirePuzzle, t as all } from "./dataset2.mjs";
import { i as printLine, t as jsonArg } from "./output.mjs";
import { defineCommand } from "citty";
//#region src/commands/verify.ts
async function selectPuzzles(args) {
	if (args.all === true) return all();
	if (args.id === void 0) throw new InvalidArgumentError("id", "pass a puzzle identifier or --all");
	return [await requirePuzzle(args.id)];
}
function formatResult(result) {
	const label = result.verified ? "OK" : result.unavailable ? "SKIP" : "FAIL";
	const detail = result.error === null ? "" : `\t${result.error}`;
	return `${label}\t${result.id}${detail}`;
}
var verify_default = defineCommand({
	meta: {
		name: "verify",
		description: "Verify that known key material derives the stored address"
	},
	args: {
		id: {
			type: "positional",
			required: false,
			description: "Puzzle identifier"
		},
		all: {
			type: "boolean",
			description: "Verify every puzzle"
		},
		quiet: {
			type: "boolean",
			alias: "q",
			description: "Suppress per-puzzle output"
		},
		...jsonArg
	},
	async run({ args }) {
		const puzzles = await selectPuzzles(args);
		const results = await Promise.all(puzzles.map((puzzle) => verify(puzzle)));
		if (args.json) printLine(toJson(results));
		else if (args.quiet !== true) for (const result of results) printLine(formatResult(result));
		if (results.some((result) => !result.verified && !result.unavailable)) process.exitCode = 1;
	}
});
//#endregion
export { verify_default as default };
