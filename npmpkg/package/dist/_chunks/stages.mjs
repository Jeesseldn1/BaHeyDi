import { S as toJson, m as formatStageReport } from "./utils2.mjs";
import { d as requirePuzzle } from "./dataset2.mjs";
import { i as printLine, t as jsonArg } from "./output.mjs";
import { defineCommand } from "citty";
//#region src/commands/stages.ts
var stages_default = defineCommand({
	meta: {
		name: "stages",
		description: "List the stages of a puzzle that runs in several, with their pages, files and published answers"
	},
	args: {
		id: {
			type: "positional",
			description: "Puzzle identifier, for example gsmg"
		},
		...jsonArg
	},
	async run({ args }) {
		const puzzle = await requirePuzzle(args.id ?? "");
		if (args.json) {
			printLine(toJson({ stages: puzzle.stages() }));
			return;
		}
		for (const line of formatStageReport(puzzle)) printLine(line);
	}
});
//#endregion
export { stages_default as default };
