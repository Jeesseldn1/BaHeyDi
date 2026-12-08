import { s as requireCollection } from "./registry.mjs";
import { S as toJson, d as formatPuzzleRecord } from "./utils2.mjs";
import { d as requirePuzzle } from "./dataset2.mjs";
import { i as printLine, t as jsonArg } from "./output.mjs";
import { defineCommand } from "citty";
//#region src/commands/show.ts
var show_default = defineCommand({
	meta: {
		name: "show",
		description: "Show one puzzle by universal identifier"
	},
	args: {
		id: {
			type: "positional",
			description: "Puzzle identifier, for example b1000/90"
		},
		...jsonArg
	},
	async run({ args }) {
		const puzzle = await requirePuzzle(args.id ?? "");
		if (args.json) {
			printLine(toJson(puzzle));
			return;
		}
		const collection = await requireCollection(puzzle.collection());
		printLine(formatPuzzleRecord(puzzle, collection.hints));
	}
});
//#endregion
export { show_default as default };
