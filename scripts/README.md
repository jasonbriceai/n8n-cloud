# Blocky Sandbox CLI

A lightweight terminal prototype that mirrors the mining/placing loop from the Ren'Py sandbox.

## Run
- With pnpm: `pnpm sandbox:cli`
- Directly: `node scripts/blocky-sandbox-cli.js`

## Commands
- `mine x y` / `place x y` — edit tiles at 0-based coordinates.
- `toggle` — switch the active action mode.
- `act x y` — perform the current mode at the given tile.
- `reset` — regenerate the starter map.
- `show` — print the current grid.
- `help` — reprint instructions.
- `quit` — exit.
