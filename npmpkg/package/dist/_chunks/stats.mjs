import { S as toJson, h as formatStats } from "./utils2.mjs";
import { g as stats } from "./dataset2.mjs";
import { i as printLine, t as jsonArg } from "./output.mjs";
import { defineCommand } from "citty";
//#region src/commands/stats.ts
var stats_default = defineCommand({
	meta: {
		name: "stats",
		description: "Print aggregate statistics for every collection"
	},
	args: jsonArg,
	async run({ args }) {
		const result = await stats();
		if (args.json) {
			printLine(toJson(result));
			return;
		}
		for (const line of formatStats(result)) printLine(line);
	}
});
//#endregion
export { stats_default as default };
