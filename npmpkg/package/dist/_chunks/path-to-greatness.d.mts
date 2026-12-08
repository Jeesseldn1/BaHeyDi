import { H as Party, _ as Puzzle, i as SingletonCollection } from "./collection.mjs";
//#region src/collections/path-to-greatness.d.ts
/**
 * Path to Greatness: Treasure Hunt. Clues inside a gameplay demo, later nine images on the site,
 * lead to the private key of a Litecoin wallet. The prize is whatever that wallet holds, and
 * donations to it raise the stakes.
 */
declare const treasureHunt: Puzzle;
/** Path to Greatness: Treasure Hunt, one Litecoin hunt by Justin Patterson. */
declare class PathToGreatnessCollection extends SingletonCollection {
  /** Stable collection key used in puzzle identifiers. */
  static readonly key = "path-to-greatness";
  /** Who published the puzzle. */
  static readonly author: Party;
  /** Every puzzle in this collection. */
  static readonly puzzles: Puzzle[];
  /** Builds the canonical collection. */
  constructor();
}
/** Canonical collection instance. */
declare const pathToGreatness: PathToGreatnessCollection;
//#endregion
export { pathToGreatness as n, treasureHunt as r, PathToGreatnessCollection as t };