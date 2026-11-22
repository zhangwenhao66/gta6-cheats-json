# GTA 6 cheat codes (JSON)

Machine-readable copy of the 61 Grand Theft Auto VI story-mode cheats published at [gtacheats6.com](https://gtacheats6.com/). Names, effects, unlock requirements, and confirmed D-pad sequences are taken from that site, not invented here.

- File: [`gta6-cheats.json`](./gta6-cheats.json)
- Source: https://gtacheats6.com/
- Change log: https://gtacheats6.com/updates
- Platforms in the source list: PS5 and Xbox Series X|S
- Dataset date: 22 November 2026 (latest entry on the site's updates page)

## Counts

| | Count |
|---|---|
| Cheats in total | 61 |
| Confirmed D-pad sequences | 17 |
| Unconfirmed (combo fields are `null`) | 44 |
| Player | 10 (4 confirmed) |
| Combat | 11 (6 confirmed) |
| Spawn Vehicle | 21 (3 confirmed) |
| Environment | 3 (1 confirmed) |
| Screen Filter | 16 (3 confirmed) |

The 44 unconfirmed entries still include the name, effect, and unlock requirement. Their `ps5` and `xbox` fields are `null` and `confirmed` is `false`. This file does not fill in those sequences.

The 17 confirmed sequences are identical on PS5 and Xbox. Only the shoulder buttons used to arm the phone differ (L1 + R1 on PlayStation, LB + RB on Xbox). Those steps are documented in the JSON `entry` object and on [How to enter cheats](https://gtacheats6.com/how-to-use-cheats).

## Field reference

Top-level:

| Field | Meaning |
|---|---|
| `source` | Canonical site the list was compiled from |
| `updated` | Date of the latest [updates](https://gtacheats6.com/updates) entry used for this file |
| `game` | Grand Theft Auto VI |
| `platforms` | Consoles the source list covers |
| `notes` | Facts stated on the site (saving, achievements, entry method, what is not in the game) |
| `entry` | Platform-specific steps to enter a confirmed combo |
| `counts` | Totals and per-category confirmed / unconfirmed counts |
| `categories` | The five in-game menu groups, with the site's short note for each |
| `cheats` | The 61 codes, in the same order as the homepage list |

Each object in `cheats`:

| Field | Meaning |
|---|---|
| `id` | Slug derived from the cheat name (stable within this file) |
| `name` | Name as shown on the site |
| `category` | One of: Player, Combat, Spawn Vehicle, Environment, Screen Filter |
| `effect` | What the cheat does, in the site's wording |
| `unlock` | The additional unlock requirement listed on the site (the Cheats menu itself also requires finishing all 91 story missions) |
| `ps5` | Confirmed D-pad sequence (`UP` / `DOWN` / `LEFT` / `RIGHT`), or `null` if unconfirmed |
| `xbox` | Same D-pad sequence as `ps5`, or `null` if unconfirmed |
| `confirmed` | `true` only when the site prints a checked sequence |
| `page` | The gtacheats6.com page that cheat's name links to |

Before entering any confirmed sequence: finish the 91-mission story, complete that cheat's own unlock, open the in-game phone with D-pad up, hold L1 (LB) and tap R1 (RB), then tap the arrows while still holding the left shoulder button. The cheat fires on the last input.

## Disclaimer

Unofficial fan reference. Not affiliated with Rockstar Games or Take-Two Interactive. This repository is a JSON export of a code list, not a game, trainer, or download. There are no APKs, EXEs, launchers, or accounts here. Cheats are entered in the retail game on a console.

An active cheat blocks manual saving and disables trophies and achievements for that session. Only a clean save restores them.

If a sequence or unlock on the site changes, prefer [gtacheats6.com/updates](https://gtacheats6.com/updates) over this file until it is refreshed.

## License

[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Attribution: [gtacheats6.com](https://gtacheats6.com/).
