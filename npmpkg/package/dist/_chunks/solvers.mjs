import { S as toJson, f as formatSolver, p as formatSolverRecord } from "./utils2.mjs";
import { f as requireSolver, h as solvers, p as resolveSolverKey } from "./dataset2.mjs";
import { i as printLine, t as jsonArg } from "./output.mjs";
import { defineCommand } from "citty";
//#region src/commands/solvers.ts
var solvers_default = defineCommand({
	meta: {
		name: "solvers",
		description: "List every named solver, or show one by solver key or puzzle identifier"
	},
	args: {
		key: {
			type: "positional",
			description: "Solver key, or a puzzle identifier",
			required: false
		},
		...jsonArg
	},
	async run({ args }) {
		if (args.key === void 0) {
			const entries = await solvers();
			printLine(args.json ? toJson(entries) : entries.map(formatSolver).join("\n"));
			return;
		}
		const entry = await requireSolver(await resolveSolverKey(args.key));
		printLine(args.json ? toJson(entry) : formatSolverRecord(entry));
	}
});
//#endregion
export { solvers_default as default };
