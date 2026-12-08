import { S as toJson } from "./utils2.mjs";
import { a as dataset } from "./dataset2.mjs";
import { i as printLine } from "./output.mjs";
import { defineCommand } from "citty";
//#region src/commands/export.ts
var export_default = defineCommand({
	meta: {
		name: "export",
		description: "Print the complete dataset built from the collection classes"
	},
	args: { compact: {
		type: "boolean",
		description: "Print without indentation"
	} },
	async run({ args }) {
		printLine(toJson(await dataset(), args.compact));
	}
});
//#endregion
export { export_default as default };
