import { D as Status, H as Party, L as Hint, Qt as Chain, _ as Puzzle, n as NamedCollection, r as NumericCollection, t as Collection, v as PuzzleData } from "./collection.mjs";
import { t as EightyBitCollection } from "./80-bit.mjs";
import { t as BitapsCollection } from "./bitaps.mjs";
import { t as BookQuizCollection } from "./book-quiz.mjs";
import { t as BraveNewWorldCollection } from "./brave-new-world.mjs";
import { t as GenesisCollection } from "./genesis.mjs";
import { t as GsmgCollection } from "./gsmg.mjs";
import { t as MineshopCollection } from "./mineshop.mjs";
import { t as MovieEnigmaCollection } from "./movie-enigma.mjs";
import { t as PathToGreatnessCollection } from "./path-to-greatness.mjs";
import { t as PicturePuzzleCollection } from "./picture-puzzle.mjs";
import { t as SatoshiBirthdayQuizCollection } from "./satoshi-birthday-quiz.mjs";
import { t as WealthInPoetryCollection } from "./wealth-in-poetry.mjs";
//#region src/version.d.ts
/** Package version. */
declare const version: string;
//#endregion
//#region src/collections/b1000.d.ts
/** Bitcoin Puzzle Transaction, addressed by puzzle number. */
declare class B1000Collection extends NumericCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "b1000";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** What the author said about the keys, in the one post the account ever made. */
  static readonly hints: Hint[];
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const b1000: B1000Collection;
//#endregion
//#region src/collections/ballet.d.ts
/** Bobby Lee's Ballet Crypto physical wallet puzzles. */
declare class BalletCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "ballet";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const ballet: BalletCollection;
//#endregion
//#region src/collections/bitimage.d.ts
/** Keys derived from image files as BIP39 entropy. */
declare class BitimageCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "bitimage";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const bitimage: BitimageCollection;
//#endregion
//#region src/collections/coin-artist.d.ts
/** Public art puzzles by coin_artist. */
declare class CoinArtistCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "coin-artist";
  /** The painter collaborated with Rhea Myers on the encoding. */
  static readonly author: Party;
  /** The final painting, not the earlier stages of the hunt. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const coinArtist: CoinArtistCollection;
//#endregion
//#region src/collections/dug.d.ts
/** The three funded targets in Dug's 2025 student treasure hunt. */
declare class DugCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "dug";
  /** Dug publishes the lecture clues on Nostr. */
  static readonly author: Party;
  /** One record per funded BIP84 address. */
  static readonly puzzles: Puzzle[];
  /** All three targets use the same seed phrase. */
  static readonly hints: Hint[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const dug: DugCollection;
//#endregion
//#region src/collections/hash-collision.d.ts
/** Peter Todd's P2SH hash-collision bounties. */
declare class HashCollisionCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "hash-collision";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const hashCollision: HashCollisionCollection;
//#endregion
//#region src/collections/iamabananaamaa.d.ts
/** IAMABananaAMAA's puzzles from the opening days of r/bitcoinpuzzles. */
declare class IAmABananaAmaaCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "iamabananaamaa";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const iAmABananaAmaa: IAmABananaAmaaCollection;
//#endregion
//#region src/collections/ledger-donjon.d.ts
/** Ledger Donjon's Capture the Fortress CTF challenges with published wallet targets. */
declare class LedgerDonjonCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "ledger-donjon";
  /** Who published the challenges. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const ledgerDonjon: LedgerDonjonCollection;
//#endregion
//#region src/collections/luckylurker.d.ts
/** Bitcoin seed riddles published by LuckyLurker. */
declare class LuckyLurkerCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "luckylurker";
  /** Paul Jones publishes the Vaults as Paul_LuckyLurker on Bitcointalk. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const luckyLurker: LuckyLurkerCollection;
//#endregion
//#region src/collections/mini.d.ts
/**
 * RetiredCoder's mini-puzzles, numbered as the author numbered them. Four are built on a solved
 * Bitcoin puzzle and pay out the Bitcoin Cash still on that puzzle's address; #4 to #6 put 0.01 BTC
 * on a fresh key.
 */
declare class MiniCollection extends NumericCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "mini";
  /** Who posted the mini-puzzles: the solver of b1000/120, 125, 130 and 135. */
  static readonly author: Party;
  /** Every puzzle in this collection, oldest first. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const mini: MiniCollection;
//#endregion
//#region src/collections/quizchain.d.ts
/** Quizchain, AoiNakamoto's numbered blocks on r/bitcoinpuzzles, addressed by block number. */
declare class QuizchainCollection extends NumericCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "quizchain";
  /** Who published the blocks: the account behind the birthday and book quizzes. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const quizchain: QuizchainCollection;
//#endregion
//#region src/collections/rushwallet.d.ts
/** KryptoKit RushWallet brainwallet contest, 2014. */
declare class RushwalletCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "rushwallet";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** The contest's shared starting clue. */
  static readonly hints: Hint[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const rushwallet: RushwalletCollection;
//#endregion
//#region src/collections/teikhos.d.ts
/**
 * Johan Nygren's TeikhosBounty contracts: each pays whoever submits the public key its stored
 * proof was masked with. Numbered in deployment order from 0, the first one, which cannot pay.
 */
declare class TeikhosCollection extends NumericCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "teikhos";
  /** Deployed and funded every contract from one address in 2018. */
  static readonly author: Party;
  /** Every contract, in deployment order. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const teikhos: TeikhosCollection;
//#endregion
//#region src/collections/warp.d.ts
/** Keybase WarpWallet challenges. */
declare class WarpCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "warp";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const warp: WarpCollection;
//#endregion
//#region src/collections/wickex.d.ts
/** Wickex's puzzle from the opening night of r/bitcoinpuzzles. */
declare class WickexCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "wickex";
  /** Who published the puzzle. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const wickex: WickexCollection;
//#endregion
//#region src/collections/zden.d.ts
/** Visual crypto puzzles by Zden. */
declare class ZdenCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "zden";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const zden: ZdenCollection;
//#endregion
//#region src/collections/index.d.ts
/**
 * Every collection shipped with the package, in manifest order. Only the key lives here. A module
 * is imported on the first lookup for its key, so importing the package evaluates no records and a
 * bundler splits each collection into its own chunk. The list keeps its literal type, so
 * `getCollection("b1000")` knows the query type of the collection it loads.
 */
declare const builtins: readonly [{
  readonly key: "80-bit";
  readonly load: () => Promise<EightyBitCollection>;
}, {
  readonly key: "arweave";
  readonly load: () => Promise<ArweaveCollection>;
}, {
  readonly key: "b1000";
  readonly load: () => Promise<B1000Collection>;
}, {
  readonly key: "ballet";
  readonly load: () => Promise<BalletCollection>;
}, {
  readonly key: "bitaps";
  readonly load: () => Promise<BitapsCollection>;
}, {
  readonly key: "bitimage";
  readonly load: () => Promise<BitimageCollection>;
}, {
  readonly key: "book-quiz";
  readonly load: () => Promise<BookQuizCollection>;
}, {
  readonly key: "brave-new-world";
  readonly load: () => Promise<BraveNewWorldCollection>;
}, {
  readonly key: "coin-artist";
  readonly load: () => Promise<CoinArtistCollection>;
}, {
  readonly key: "dug";
  readonly load: () => Promise<DugCollection>;
}, {
  readonly key: "genesis";
  readonly load: () => Promise<GenesisCollection>;
}, {
  readonly key: "gsmg";
  readonly load: () => Promise<GsmgCollection>;
}, {
  readonly key: "hash-collision";
  readonly load: () => Promise<HashCollisionCollection>;
}, {
  readonly key: "iamabananaamaa";
  readonly load: () => Promise<IAmABananaAmaaCollection>;
}, {
  readonly key: "ledger-donjon";
  readonly load: () => Promise<LedgerDonjonCollection>;
}, {
  readonly key: "luckylurker";
  readonly load: () => Promise<LuckyLurkerCollection>;
}, {
  readonly key: "mineshop";
  readonly load: () => Promise<MineshopCollection>;
}, {
  readonly key: "mini";
  readonly load: () => Promise<MiniCollection>;
}, {
  readonly key: "movie-enigma";
  readonly load: () => Promise<MovieEnigmaCollection>;
}, {
  readonly key: "path-to-greatness";
  readonly load: () => Promise<PathToGreatnessCollection>;
}, {
  readonly key: "picture-puzzle";
  readonly load: () => Promise<PicturePuzzleCollection>;
}, {
  readonly key: "quizchain";
  readonly load: () => Promise<QuizchainCollection>;
}, {
  readonly key: "rushwallet";
  readonly load: () => Promise<RushwalletCollection>;
}, {
  readonly key: "satoshi-birthday-quiz";
  readonly load: () => Promise<SatoshiBirthdayQuizCollection>;
}, {
  readonly key: "teikhos";
  readonly load: () => Promise<TeikhosCollection>;
}, {
  readonly key: "warp";
  readonly load: () => Promise<WarpCollection>;
}, {
  readonly key: "wealth-in-poetry";
  readonly load: () => Promise<WealthInPoetryCollection>;
}, {
  readonly key: "wickex";
  readonly load: () => Promise<WickexCollection>;
}, {
  readonly key: "zden";
  readonly load: () => Promise<ZdenCollection>;
}];
//#endregion
//#region src/core/registry.d.ts
/** Any concrete collection, regardless of its query type. */
type AnyCollection = Collection<number | string> | Collection<string> | Collection<string | void>;
/** One collection the registry knows: its key plus a loader for the canonical instance. */
interface CollectionEntry {
  readonly key: string;
  /** Resolves the instance; for a built-in that's a literal `import()` of its module. */
  readonly load: () => Promise<AnyCollection>;
}
declare const aliasPairs: readonly [readonly ["peter_todd", "hash-collision"], readonly ["warpwallet", "warp"], readonly ["book_quiz", "book-quiz"], readonly ["brave_new_world", "brave-new-world"], readonly ["coin_artist", "coin-artist"], readonly ["hash_collision", "hash-collision"], readonly ["ledger_donjon", "ledger-donjon"], readonly ["movie_enigma", "movie-enigma"], readonly ["picture_puzzle", "picture-puzzle"], readonly ["satoshi_birthday_quiz", "satoshi-birthday-quiz"]];
type QueryOf<C> = C extends Collection<infer Query> ? Query : never;
type Builtin = (typeof builtins)[number];
type Alias = (typeof aliasPairs)[number];
/**
 * The collection type behind every built-in key and historical alias, by the query it takes: `b1000`
 * is a `Collection<number | string>`, `gsmg` a `Collection<string | void>`. The type stays when a
 * registration replaces a built-in key, so a fork should take the same queries.
 */
type BuiltinCollections = { readonly [E in Builtin as E["key"]]: Collection<QueryOf<Awaited<ReturnType<E["load"]>>>>; } & { readonly [A in Alias as A[0]]: Collection<QueryOf<Awaited<ReturnType<Extract<Builtin, {
  key: A[1];
}>["load"]>>>>; };
/** A built-in collection key or historical alias. */
type BuiltinKey = keyof BuiltinCollections;
/**
 * Registers a collection under its stable key, or replaces what the key held. Built-ins are listed
 * already. This is the door for collections outside the package.
 *
 * @param {AnyCollection | CollectionEntry} collection - Collection instance or lazy entry.
 */
declare function registerCollection(collection: AnyCollection | CollectionEntry): void;
/**
 * Every registered collection key in registration order, without loading anything.
 *
 * @returns {readonly string[]} The keys, nothing loaded.
 */
declare function collectionKeys(): readonly string[];
/**
 * Whether a collection key or historical alias resolves, without loading anything.
 *
 * @param {string} name - Collection key or historical alias.
 * @returns {boolean} `true` for a known key or alias.
 */
declare function hasCollection(name: string): boolean;
/**
 * Loads a collection by canonical key or historical alias. A built-in's module is imported on the
 * first call for its key, and parallel callers share that one import. A built-in key comes back typed
 * with its query, so `(await getCollection("b1000")).get(71)` compiles.
 *
 * @param {string} name - Collection key or historical alias.
 * @returns {Promise<AnyCollection | undefined>} The collection, or `undefined` when no entry has that key.
 */
declare function getCollection<K extends BuiltinKey>(name: K): Promise<BuiltinCollections[K]>;
declare function getCollection(name: string): Promise<AnyCollection | undefined>;
/**
 * Loads a collection or throws a typed error. A built-in key comes back typed with its query, as in
 * `getCollection`.
 *
 * @param {string} name - Collection key or historical alias.
 * @returns {Promise<AnyCollection>} The collection.
 */
declare function requireCollection<K extends BuiltinKey>(name: K): Promise<BuiltinCollections[K]>;
declare function requireCollection(name: string): Promise<AnyCollection>;
/**
 * Loads every registered collection, in registration order, one module after another. The frozen
 * array is shared until the next registration, so callers can memoize on it.
 *
 * The loads are serial on purpose. Every collection module imports the same core modules, and a
 * host loader that re-evaluates a module per importer, such as the jiti loader Pi runs extensions
 * under, re-enters those shared modules when the imports overlap and hands the second importer a
 * half-initialized namespace. Twenty-four local modules cost nothing to load in order.
 *
 * @returns {Promise<readonly AnyCollection[]>} Every collection, loaded once and frozen.
 */
declare function collections(): Promise<readonly AnyCollection[]>;
//#endregion
//#region src/core/dataset.d.ts
/** Aggregate puzzle statistics. */
interface Stats {
  readonly claimed: number;
  readonly expired: number;
  readonly solved: number;
  readonly swept: number;
  readonly total: number;
  readonly total_prize: Readonly<Record<string, number>>;
  readonly unsolved: number;
  readonly unsolved_prize: Readonly<Record<string, number>>;
  readonly with_pubkey: number;
}
/** One collection as it appears in a serialized dataset. Absent hints are omitted, never null. */
interface DatasetCollection {
  readonly author: Party;
  readonly hints?: readonly Hint[];
  readonly name: string;
  readonly puzzles: readonly PuzzleData[];
}
/** Serializable snapshot of every registered collection. */
interface Dataset {
  readonly collections: readonly DatasetCollection[];
  readonly data_version: string;
  readonly version: string;
}
/** One registered collection as every discovery surface lists it. */
interface CollectionSummary {
  readonly author: string | undefined;
  readonly claimed: number;
  readonly expired: number;
  readonly key: string;
  readonly solved: number;
  readonly swept: number;
  readonly total: number;
  readonly unsolved: number;
}
/** One author as the registry sees it: the record and the collections it published. */
interface AuthorEntry {
  readonly author: Party;
  readonly collections: readonly string[];
  readonly key: string;
  readonly puzzles: number;
}
/** One puzzle on a solver's record, with what the puzzle says about the solve. */
interface SolveEntry {
  readonly chain: Chain;
  /** The prize's unit, the chain symbol unless the puzzle names another. */
  readonly currency: string;
  readonly id: string;
  readonly prize?: number;
  readonly solvedAt?: string;
  readonly status: Status;
}
/**
 * One solver as the registry sees it: the records of every puzzle credited to its key, joined into
 * one, and those puzzles in dataset order.
 */
interface SolverEntry {
  /** Collections published by an author with the same key, the same party on the other side. */
  readonly authored: readonly string[];
  readonly collections: readonly string[];
  readonly key: string;
  readonly solver: Party;
  readonly solves: readonly SolveEntry[];
}
/** Optional constraints for selecting puzzles across the registry. */
interface PuzzleQuery {
  readonly address?: string | undefined;
  readonly chain?: Chain | undefined;
  readonly collection?: string | undefined;
  readonly status?: Status | undefined;
  readonly withPubkey?: boolean | undefined;
}
/**
 * Loads every collection and returns all puzzles in stable collection and class order.
 *
 * @returns {Promise<readonly Puzzle[]>} Every puzzle, in stable collection and class order.
 */
declare function all(): Promise<readonly Puzzle[]>;
/**
 * Lists every registered collection with its author and status counts, in registration order.
 *
 * @returns {Promise<readonly CollectionSummary[]>} One summary per registered collection.
 */
declare function collectionSummaries(): Promise<readonly CollectionSummary[]>;
/**
 * Every author in registration order, one entry per author key. A collection whose author has no
 * key of its own is listed under the collection's key, so every collection has an author page.
 *
 * @returns {Promise<readonly AuthorEntry[]>} One entry per author.
 */
declare function authors(): Promise<readonly AuthorEntry[]>;
/**
 * Looks an author up by key, loading every collection.
 *
 * @param {string} key - The author key, or a collection key for an author without one.
 * @returns {Promise<AuthorEntry | undefined>} The author, or `undefined` when no collection names it.
 */
declare function getAuthor(key: string): Promise<AuthorEntry | undefined>;
/**
 * Looks an author up or throws, naming the keys that do resolve.
 *
 * @param {string} key - The author key.
 * @returns {Promise<AuthorEntry>} The author.
 */
declare function requireAuthor(key: string): Promise<AuthorEntry>;
/**
 * Every named solver in dataset order of its first solve, one entry per solver key. A solver
 * record without a key, which is every solver known only by the address it swept to, has no entry.
 *
 * @returns {Promise<readonly SolverEntry[]>} One entry per solver key.
 */
declare function solvers(): Promise<readonly SolverEntry[]>;
/**
 * Looks a solver up by key, loading every collection.
 *
 * @param {string} key - The solver key.
 * @returns {Promise<SolverEntry | undefined>} The solver, or `undefined` when no puzzle credits it.
 */
declare function getSolver(key: string): Promise<SolverEntry | undefined>;
/**
 * Looks a solver up or throws, naming the keys that do resolve.
 *
 * @param {string} key - The solver key.
 * @returns {Promise<SolverEntry>} The solver.
 */
declare function requireSolver(key: string): Promise<SolverEntry>;
/**
 * Selects puzzles, optionally narrowed to one collection, a target address, a chain, a status,
 * or a known public key.
 *
 * @param {PuzzleQuery} [query] - Query in the collection's own terms.
 * @returns {Promise<readonly Puzzle[]>} The puzzles that satisfy the query.
 */
declare function selectPuzzles(query?: PuzzleQuery): Promise<readonly Puzzle[]>;
/**
 * Looks up a puzzle by its universal identifier, loading only its collection. A historical
 * alias in the collection segment resolves too, so `peter_todd/sha1` finds `hash-collision/sha1`.
 *
 * @param {string} id - Universal puzzle identifier.
 * @returns {Promise<Puzzle | undefined>} The puzzle, or `undefined` when no collection claims the identifier.
 */
declare function get(id: string): Promise<Puzzle | undefined>;
/**
 * Looks up a puzzle or throws a typed not found error. The error says what the identifier's
 * collection does hold, or which collections exist when the identifier named none, so a caller
 * that guessed wrong recovers without a second lookup. When one puzzle explains the miss, the
 * error names it first: `B1000/71` and `b100/71` mean `b1000/71`, and a bare `135` means the one
 * puzzle of that name, `b1000/135`.
 *
 * @param {string} id - Universal puzzle identifier.
 * @returns {Promise<Puzzle>} The puzzle.
 */
declare function requirePuzzle(id: string): Promise<Puzzle>;
/**
 * Frozen aggregate statistics, cached for each registry snapshot.
 *
 * @returns {Promise<Stats>} Counts per status, the pubkey count and prize totals.
 */
declare function stats(): Promise<Stats>;
/**
 * Every collection as serializable data, in registration order.
 *
 * @returns {Promise<readonly DatasetCollection[]>} One serializable entry per collection.
 */
declare function datasetCollections(): Promise<readonly DatasetCollection[]>;
/**
 * A deterministic 12-character hash of the serialized puzzle data. It changes with the records and
 * nowhere else, so a consumer can cache a snapshot and compare it later without a build step.
 *
 * @returns {Promise<string>} The first 12 hex characters of SHA-256 over the serialized collections.
 */
declare function dataVersion(): Promise<string>;
/**
 * The complete serializable dataset envelope, frozen over the memoized collections.
 *
 * @returns {Promise<Dataset>} `{ version, data_version, collections }`.
 */
declare function dataset(): Promise<Dataset>;
//#endregion
//#region src/collections/arweave.d.ts
/** Tiamat's Arweave bounties. */
declare class ArweaveCollection extends NamedCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "arweave";
  /** Who published the puzzles. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const arweave: ArweaveCollection;
//#endregion
export { LedgerDonjonCollection as $, collectionKeys as A, wickex as B, selectPuzzles as C, BuiltinCollections as D, AnyCollection as E, requireCollection as F, RushwalletCollection as G, warp as H, builtins as I, quizchain as J, rushwallet as K, ZdenCollection as L, getCollection as M, hasCollection as N, BuiltinKey as O, registerCollection as P, luckyLurker as Q, zden as R, requireSolver as S, stats as T, TeikhosCollection as U, WarpCollection as V, teikhos as W, mini as X, MiniCollection as Y, LuckyLurkerCollection as Z, get as _, Dataset as a, DugCollection as at, requireAuthor as b, SolveEntry as c, coinArtist as ct, all as d, BalletCollection as dt, ledgerDonjon as et, authors as f, ballet as ft, datasetCollections as g, dataset as h, version as ht, CollectionSummary as i, hashCollision as it, collections as j, CollectionEntry as k, SolverEntry as l, BitimageCollection as lt, dataVersion as m, b1000 as mt, arweave as n, iAmABananaAmaa as nt, DatasetCollection as o, dug as ot, collectionSummaries as p, B1000Collection as pt, QuizchainCollection as q, AuthorEntry as r, HashCollisionCollection as rt, PuzzleQuery as s, CoinArtistCollection as st, ArweaveCollection as t, IAmABananaAmaaCollection as tt, Stats as u, bitimage as ut, getAuthor as v, solvers as w, requirePuzzle as x, getSolver as y, WickexCollection as z };