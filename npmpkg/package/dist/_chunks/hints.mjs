import { s as requireCollection } from "./registry.mjs";
import { S as toJson, g as hintAssets, s as formatHintReport } from "./utils2.mjs";
import { d as requirePuzzle } from "./dataset2.mjs";
import { i as printLine, t as jsonArg } from "./output.mjs";
import { defineCommand } from "citty";
//#region src/commands/hints.ts
var hints_default = defineCommand({
	meta: {
		name: "hints",
		description: "List the hints that hold for one puzzle, its collection's and its own, and the hint files it ships"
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
		const collection = await requireCollection(puzzle.collection());
		if (args.json) {
			printLine(toJson({
				hints: collection.hintsById(puzzle.id()),
				hintAssets: hintAssets(puzzle)
			}));
			return;
		}
		for (const line of formatHintReport(puzzle, collection.hints)) printLine(line);
	}
});
//#endregion
export { hints_default as default };
