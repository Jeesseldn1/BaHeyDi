import { defineCommand } from "citty";
//#region src/commands/mcp.ts
var mcp_default = defineCommand({
	meta: {
		name: "mcp",
		description: "Run the puzzle data MCP server over stdio"
	},
	async run() {
		const [{ createMcpServer }, { StdioServerTransport }] = await Promise.all([import("../mcp.mjs"), import("@modelcontextprotocol/sdk/server/stdio.js")]);
		await createMcpServer().connect(new StdioServerTransport());
	}
});
//#endregion
export { mcp_default as default };
