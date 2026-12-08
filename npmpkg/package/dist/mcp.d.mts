import { Server } from "@modelcontextprotocol/sdk/server/index.js";
import { CallToolResult, Tool } from "@modelcontextprotocol/sdk/types.js";
//#region src/mcp.d.ts
/**
 * The `tools/list` entries, in order. Every tool only reads, so the hints differ in `openWorldHint`
 * alone, which is true for the tools that ask an explorer.
 */
export declare const toolListings: readonly Tool[];
/**
 * Runs one tool the way `tools/call` does: an unknown name, a schema miss and an executor failure
 * all come back as an error result, never as a throw, so every transport answers with the same text.
 *
 * @param {string} name - The tool's name, such as `puzzles_show`.
 * @param {Readonly<Record<string, unknown>>} args - The arguments the client sent.
 * @returns {Promise<CallToolResult>} The tool's text, or the sanitized error.
 */
export declare function callTool(name: string, args: Readonly<Record<string, unknown>>): Promise<CallToolResult>;
/**
 * Creates an unconnected MCP server exposing the puzzle data tools. It sits on the low-level
 * `Server`, deprecated or not: `McpServer.registerTool` takes Zod only, and the schemas are TypeBox
 * because Pi shares them.
 *
 * @returns {Server} The unconnected MCP server exposing the puzzle data tools.
 */
export declare function createMcpServer(): Server;
//#endregion