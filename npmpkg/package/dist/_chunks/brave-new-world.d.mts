import { H as Party, _ as Puzzle, i as SingletonCollection } from "./collection.mjs";
//#region src/collections/brave-new-world.d.ts
/**
 * A collage titled "Welcome to the Brave New World": the Statue of Liberty, George Floyd, Trump
 * against Biden, surveillance cameras, lines of runes and "Find the seed phrase" behind it all. The
 * address is written up the left edge. The post has a title and nothing else, so the picture is the
 * whole puzzle.
 */
declare const braveNewWorldPuzzle: Puzzle;
/** Brave New World, one picture puzzle by stsh_n. */
declare class BraveNewWorldCollection extends SingletonCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "brave-new-world";
  /** Who published the puzzle. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const braveNewWorld: BraveNewWorldCollection;
//#endregion
export { braveNewWorld as n, braveNewWorldPuzzle as r, BraveNewWorldCollection as t };