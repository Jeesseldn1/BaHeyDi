//#region src/tool-operations.d.ts
/** Result shape shared by the MCP server and the Pi/OMP extensions. */
export interface ToolResult {
  content: Array<{
    type: "text";
    text: string;
  }>;
  details: Record<string, unknown>;
}
/** Maximum number of puzzles a single list call may return. */
export declare const MAX_LIST_LIMIT = 500;
/** Default number of puzzles returned by the list tool. */
export declare const DEFAULT_LIST_LIMIT = 50;
/** What every tool surface registers about one tool; the schema is built per harness. */
export interface ToolFacts {
  readonly description: string;
  readonly name: string;
  /** Whether the tool reaches beyond the bundled dataset, for example a block explorer. */
  readonly openWorld: boolean;
  readonly promptGuidelines: readonly string[];
  readonly promptSnippet: string;
  readonly title: string;
}
/** Names, prose, parameter constraints, and status values shared by MCP, Pi, and OMP. */
export declare const facts: {
  readonly tools: {
    readonly stats: {
      readonly name: "puzzles_stats";
      readonly title: "Puzzle Statistics";
      readonly description: "Report totals, status counts, and prize sums across every puzzle collection.";
      readonly promptSnippet: "Use puzzles_stats for dataset-wide crypto puzzle and bounty totals.";
      readonly promptGuidelines: readonly ["Call it before listing puzzles to know how large the dataset is."];
      readonly openWorld: false;
    };
    readonly collections: {
      readonly name: "puzzles_collections";
      readonly title: "Puzzle Collections";
      readonly description: "List every puzzle collection with its author and its puzzle count per status.";
      readonly promptSnippet: "Use puzzles_collections to learn which collections exist before listing puzzles.";
      readonly promptGuidelines: readonly ["A collection key is the first segment of a puzzle identifier, for example b1000 in b1000/90."];
      readonly openWorld: false;
    };
    readonly authors: {
      readonly name: "puzzles_authors";
      readonly title: "Puzzle Authors";
      readonly description: "List every puzzle author with its kind, the collections it published and its puzzle count.";
      readonly promptSnippet: "Use puzzles_authors to learn who published which collections.";
      readonly promptGuidelines: readonly ["An author key is kebab-case, for example peter-todd; a collection key also resolves to its author."];
      readonly openWorld: false;
    };
    readonly author: {
      readonly name: "puzzles_author";
      readonly title: "Show Author";
      readonly description: "Show one author's record: name, kind, aliases, collections, profiles, addresses and the sourced facts public pages state about them.";
      readonly promptSnippet: "Use puzzles_author for who is behind a collection and what public sources say about them, with the page that says it.";
      readonly promptGuidelines: readonly ["A fact is one sentence a public page states, with that page as its source; it is not a verified biography.", "A pseudonymous author is recorded under the handle; the record does not name the person behind it."];
      readonly openWorld: false;
    };
    readonly solvers: {
      readonly name: "puzzles_solvers";
      readonly title: "Puzzle Solvers";
      readonly description: "List every named puzzle solver with its kind, the puzzles credited to it and the collections it also published.";
      readonly promptSnippet: "Use puzzles_solvers to learn who solved which puzzles.";
      readonly promptGuidelines: readonly ["A solver key is kebab-case, for example retired-coder; a puzzle identifier also resolves to its solver.", "A solver known only by the address the prize went to has no key and is not listed."];
      readonly openWorld: false;
    };
    readonly solver: {
      readonly name: "puzzles_solver";
      readonly title: "Show Solver";
      readonly description: "Show one solver's record: name, kind, every solve with its date and prize, profiles, addresses and the sourced facts public pages state about them.";
      readonly promptSnippet: "Use puzzles_solver for who solved a puzzle, what else they solved, and what public sources say about them, with the page that says it.";
      readonly promptGuidelines: readonly ["A fact is one sentence a public page states, with that page as its source; it is not a verified biography.", "A pseudonymous solver is recorded under the handle; the record does not name the person behind it."];
      readonly openWorld: false;
    };
    readonly show: {
      readonly name: "puzzles_show";
      readonly title: "Show Puzzle";
      readonly description: "Show one puzzle's address, status, key material, hints, and explorer links.";
      readonly promptSnippet: "Use puzzles_show to inspect a single puzzle by identifier.";
      readonly promptGuidelines: readonly ["Identifiers are collection/name, for example b1000/90, or gsmg."];
      readonly openWorld: false;
    };
    readonly hints: {
      readonly name: "puzzles_hints";
      readonly title: "Puzzle Hints";
      readonly description: "List a puzzle's own and inherited hints with sources, optional confirmations, separately labeled published answers, and hint files.";
      readonly promptSnippet: "Use puzzles_hints for what the author or the community said about a puzzle before searching for its key.";
      readonly promptGuidelines: readonly ["An official hint comes from the puzzle's author; a community hint comes from anyone else and may be wrong.", "The source is the published hint. An optional confirmation links to an archive or another publication of that same hint, not general information about the puzzle.", "An answer records a published response to one hint, not a verified puzzle solution or key."];
      readonly openWorld: false;
    };
    readonly stages: {
      readonly name: "puzzles_stages";
      readonly title: "Puzzle Stages";
      readonly description: "List the stages of a puzzle that runs in several, in the author's order: what each one shows, the pages and files the author published for it, the repository copies, and the published answer when somebody solved it.";
      readonly promptSnippet: "Use puzzles_stages to walk a multi-stage puzzle step by step and see which steps already have a public answer.";
      readonly promptGuidelines: readonly ["A stage's about line describes it and never gives its answer; the answer, when there is one, carries its own source and date.", "A stage without an answer is not proven unsolvable, only unsolved in public as far as the record knows."];
      readonly openWorld: false;
    };
    readonly list: {
      readonly name: "puzzles_list";
      readonly title: "List Puzzles";
      readonly description: "List puzzles filtered by target address, collection, chain, status, and public key availability, in dataset order. When a next offset is returned, pass it as offset with the same filters to continue.";
      readonly promptSnippet: "Use puzzles_list to browse puzzles by collection, chain or status, or to find the puzzle an address belongs to.";
      readonly promptGuidelines: readonly ["Prefer a collection, chain or status filter over listing everything.", "Almost every puzzle is on Bitcoin, so a chain filter is the way to find the few that are not.", "Given an address, pass it as address instead of listing the dataset and reading every row. An empty result means no puzzle pays to it, unless the answer names a puzzle the other filters left out.", "Follow the next offset with the same filters instead of raising limit and repeating earlier rows."];
      readonly openWorld: false;
    };
    readonly verify: {
      readonly name: "puzzles_verify";
      readonly title: "Verify Puzzle Key";
      readonly description: "Check that a puzzle's recorded key material derives its stored address.";
      readonly promptSnippet: "Use puzzles_verify to confirm recorded key material before trusting it.";
      readonly promptGuidelines: readonly ["An expected failure is a result, not an error."];
      readonly openWorld: false;
    };
    readonly balance: {
      readonly name: "puzzles_balance";
      readonly title: "Puzzle Balance";
      readonly description: "Fetch the current on-chain balance of a puzzle address.";
      readonly promptSnippet: "Use puzzles_balance for the live balance of a puzzle address.";
      readonly promptGuidelines: readonly ["This call reaches a public block explorer.", "Ethereum reads Blockscout, or Etherscan once apiKey or ETHERSCAN_API_KEY holds its key.", "It counts the chain's own coin, so a prize paid in a token such as DAI is not in it."];
      readonly openWorld: true;
    };
  };
  readonly parameters: {
    readonly id: {
      readonly minLength: 1;
      readonly maxLength: 100;
      readonly description: "Universal puzzle identifier, for example b1000/90 or gsmg";
    };
    readonly address: {
      readonly minLength: 1;
      readonly maxLength: 128;
      readonly description: "The puzzle paying to this address. Case only matters where the chain says it does, so an EIP-55 Ethereum address and an uppercased bech32 one both resolve";
    };
    readonly chain: {
      readonly description: "Only puzzles on one blockchain";
    };
    readonly collection: {
      readonly minLength: 1;
      readonly maxLength: 50;
      readonly description: "Collection key, for example b1000";
    };
    readonly author: {
      readonly minLength: 1;
      readonly maxLength: 50;
      readonly description: "Author key, for example peter-todd, or a collection key such as hash-collision";
    };
    readonly solver: {
      readonly minLength: 1;
      readonly maxLength: 100;
      readonly description: "Solver key, for example retired-coder, or a puzzle identifier such as b1000/135";
    };
    readonly status: {
      readonly description: "Lifecycle status: unsolved, solved, claimed (prize taken, key unpublished), swept (taken after the public key leaked), or expired (the author took it back)";
    };
    readonly withPubkey: {
      readonly description: "Only puzzles with a known public key";
    };
    readonly limit: {
      readonly minimum: 1;
      readonly maximum: 500;
      readonly description: "Maximum puzzles to return (default 50)";
    };
    readonly offset: {
      readonly minimum: 0;
      readonly maximum: number;
      readonly description: "Number of matching puzzles to skip (default 0). Use the returned next offset.";
    };
    readonly apiKey: {
      readonly maxLength: 200;
      readonly description: "Provider API key; Ethereum falls back to ETHERSCAN_API_KEY, Bitcoin Cash to BLOCKCHAIR_API_KEY";
    };
  };
  /**
   * Spelled out rather than imported, because `core/chains.ts` pulls in `@agntn/chains` and tool
   * discovery loads this table. `test/unit/tool-schemas.test.ts` pins the list to the library's.
   */
  readonly chains: readonly ["arweave", "bitcoin", "bitcoincash", "decred", "ethereum", "litecoin", "monero"];
  readonly statuses: ("claimed" | "expired" | "solved" | "swept" | "unsolved")[];
};
/** Parameters accepted by the list tool. */
export interface ListParams {
  readonly address?: string;
  readonly chain?: string;
  readonly collection?: string;
  readonly limit?: number;
  readonly offset?: number;
  readonly status?: string;
  readonly withPubkey?: boolean;
}
/**
 * The arguments each tool takes, in the order an error names them. The tools without arguments
 * take any object, like their open schemas. `test/unit/tool-schemas.test.ts` pins the table to
 * the schemas.
 */
export declare const toolArguments: {
  readonly stats: readonly [];
  readonly collections: readonly [];
  readonly authors: readonly [];
  readonly author: readonly ["key"];
  readonly solvers: readonly [];
  readonly solver: readonly ["key"];
  readonly show: readonly ["id"];
  readonly hints: readonly ["id"];
  readonly stages: readonly ["id"];
  readonly list: ("address" | "chain" | "collection" | "limit" | "offset" | "status" | "withPubkey")[];
  readonly verify: readonly ["id"];
  readonly balance: readonly ["id", "apiKey"];
};
/**
 * Rejects an argument the tool does not declare, so a host that skips schema validation still
 * refuses `with_pubkey` instead of listing every puzzle as if the filter held. The Pi and OMP
 * wrappers call it before they pick their arguments out of the object.
 *
 * @param {keyof typeof toolArguments} tool - The tool's short name, such as `show`.
 * @param {unknown} params - The arguments the caller passed.
 */
export declare function assertArguments(tool: keyof typeof toolArguments, params: unknown): void;
/**
 * Dataset-wide puzzle statistics for a model.
 *
 * @returns {Promise<ToolResult>} The totals as text, with the stats and the data version in `details`.
 */
export declare function statsTool(): Promise<ToolResult>;
/**
 * Lists every collection with its author and status counts, the same rows the CLI prints.
 *
 * @returns {Promise<ToolResult>} One line per collection with its counts and author.
 */
export declare function collectionsTool(): Promise<ToolResult>;
/**
 * Lists every author with its collections, the same rows the CLI prints.
 *
 * @returns {Promise<ToolResult>} One line per author, with the entries in `details`.
 */
export declare function authorsTool(): Promise<ToolResult>;
/**
 * One author's complete record for a model.
 *
 * @param {string} key - Author key, or a collection key.
 * @returns {Promise<ToolResult>} The record as text, with the author entry in `details`.
 */
export declare function authorTool(key: string): Promise<ToolResult>;
/**
 * Lists every named solver with its solves, the same rows the CLI prints.
 *
 * @returns {Promise<ToolResult>} One line per solver, with the entries in `details`.
 */
export declare function solversTool(): Promise<ToolResult>;
/**
 * One solver's complete record for a model.
 *
 * @param {string} key - Solver key, or a puzzle identifier.
 * @returns {Promise<ToolResult>} The record as text, with the solver entry in `details`.
 */
export declare function solverTool(key: string): Promise<ToolResult>;
/**
 * One puzzle's complete record for a model.
 *
 * @param {string} id - Universal puzzle identifier.
 * @returns {Promise<ToolResult>} The record as text, with the puzzle and every hint that holds for it in `details`.
 */
export declare function showTool(id: string): Promise<ToolResult>;
/**
 * The stages of one puzzle in the author's order, as `puzzles_show` prints them.
 *
 * @param {string} id - Universal puzzle identifier.
 * @returns {Promise<ToolResult>} The stages as text, with the stage list in `details`.
 */
export declare function stagesTool(id: string): Promise<ToolResult>;
/**
 * Every hint that holds for one puzzle, the collection's and its own, in the blocks `puzzles_show`
 * prints them in, then the hint files the record ships.
 *
 * @param {string} id - Universal puzzle identifier.
 * @returns {Promise<ToolResult>} The hints as text, with the joined list and the hint links in `details`.
 */
export declare function hintsTool(id: string): Promise<ToolResult>;
/**
 * Lists puzzles filtered by collection, status, and public key availability. An address the
 * other filters ruled out names the puzzle it belongs to, so an empty page never reads as an
 * address the dataset does not know.
 *
 * @param {ListParams} params - Validated tool parameters.
 * @returns {Promise<ToolResult>} One page, with a next offset only when more matches remain.
 */
export declare function listTool(params: ListParams): Promise<ToolResult>;
/**
 * Derives the stored address, loading crypto only after the puzzle is found.
 *
 * @param {string} id - Universal puzzle identifier.
 * @returns {Promise<ToolResult>} The verification outcome for the puzzle.
 */
export declare function verifyTool(id: string): Promise<ToolResult>;
/**
 * Fetches a puzzle address balance from its chain.
 *
 * @param {string} id - Universal puzzle identifier.
 * @param {string} [apiKey] - Provider API key, when the chain needs one.
 * @returns {Promise<ToolResult>} The puzzle address balance.
 */
export declare function balanceTool(id: string, apiKey?: string): Promise<ToolResult>;
//#endregion