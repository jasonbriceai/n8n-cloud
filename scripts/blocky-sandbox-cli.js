#!/usr/bin/env node
/*
 * Blocky Sandbox CLI prototype
 * Simple grid-based mine/place loop inspired by the Ren'Py demo.
 */

const readline = require('readline');

const WIDTH = 8;
const HEIGHT = 6;
const DIRT_SYMBOL = '#';
const AIR_SYMBOL = '.';

function createWorld() {
  const rows = [];
  for (let y = 0; y < HEIGHT; y++) {
    const row = [];
    for (let x = 0; x < WIDTH; x++) {
      const isSurface = y <= 1;
      row.push(isSurface && x % 2 === 0 ? AIR_SYMBOL : DIRT_SYMBOL);
    }
    rows.push(row);
  }
  return rows;
}

class GameState {
  constructor() {
    this.reset();
  }

  reset() {
    this.grid = createWorld();
    this.mode = 'mine';
    this.inventory = 0;
  }

  toggleMode() {
    this.mode = this.mode === 'mine' ? 'place' : 'mine';
  }

  withinBounds(x, y) {
    return x >= 0 && x < WIDTH && y >= 0 && y < HEIGHT;
  }

  mine(x, y) {
    if (!this.withinBounds(x, y)) return 'Out of bounds.';
    if (this.grid[y][x] !== DIRT_SYMBOL) return 'Nothing to mine here.';
    this.grid[y][x] = AIR_SYMBOL;
    this.inventory += 1;
    return `Mined (${x}, ${y}). Dirt in inventory: ${this.inventory}.`;
  }

  place(x, y) {
    if (!this.withinBounds(x, y)) return 'Out of bounds.';
    if (this.grid[y][x] !== AIR_SYMBOL) return 'Tile already filled.';
    if (this.inventory <= 0) return 'No dirt to place.';
    this.grid[y][x] = DIRT_SYMBOL;
    this.inventory -= 1;
    return `Placed dirt at (${x}, ${y}). Dirt left: ${this.inventory}.`;
  }

  act(x, y) {
    return this.mode === 'mine' ? this.mine(x, y) : this.place(x, y);
  }

  render() {
    const header = '   ' + [...Array(WIDTH).keys()].map((n) => n.toString()).join(' ');
    const lines = this.grid
      .map((row, idx) => `${idx.toString().padStart(2, ' ')} ${row.join(' ')}`)
      .join('\n');
    return `${header}\n${lines}\nMode: ${this.mode} | Dirt: ${this.inventory}`;
  }
}

const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout,
  prompt: '> ',
});

const state = new GameState();

function printWelcome() {
  console.log('Blocky Sandbox CLI');
  console.log('Commands:');
  console.log('  mine x y     - mine a tile');
  console.log('  place x y    - place dirt');
  console.log('  act x y      - perform current mode at x y');
  console.log('  toggle       - switch between mine/place');
  console.log('  reset        - regenerate world');
  console.log('  show         - print the grid');
  console.log('  help         - show commands');
  console.log('  quit         - exit');
  console.log('Coordinates use 0-based x y. Example: "mine 2 1"');
  console.log('\n' + state.render());
}

function handleCommand(line) {
  const [cmd, xArg, yArg] = line.trim().split(/\s+/);
  const x = Number(xArg);
  const y = Number(yArg);

  switch (cmd) {
    case 'mine':
      console.log(state.mine(x, y));
      break;
    case 'place':
      console.log(state.place(x, y));
      break;
    case 'act':
      console.log(state.act(x, y));
      break;
    case 'toggle':
      state.toggleMode();
      console.log(`Mode switched to ${state.mode}.`);
      break;
    case 'reset':
      state.reset();
      console.log('World reset.');
      break;
    case 'show':
      break;
    case 'help':
      printWelcome();
      rl.prompt();
      return;
    case 'quit':
    case 'exit':
      rl.close();
      return;
    default:
      console.log('Unknown command. Type "help" for options.');
  }
  console.log('\n' + state.render());
  rl.prompt();
}

rl.on('line', handleCommand);
rl.on('close', () => process.exit(0));

printWelcome();
rl.prompt();
