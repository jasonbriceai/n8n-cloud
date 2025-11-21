# Terraria in Minecraft Style and Physics

This document sketches a design for building a Terraria-inspired 2D sandbox game rendered with blocky, voxel-inspired art and Minecraft-like physics interactions.

> **Current status**: Two small prototypes exist for quick playtesting:
> - **Ren'Py launcher demo** in `renpy_launcher_demo/` for click-to-mine/place on a small grid.
> - **Terminal CLI sandbox** via `pnpm sandbox:cli` or `node scripts/blocky-sandbox-cli.js` for keyboard-driven mining/placing.
> These are proof-of-concept only; the fully featured game still needs to be implemented (e.g., in Godot, Unity, Phaser, or a custom web/desktop renderer) following the plan below. A recommended next milestone is a physics sandbox that spawns the player in a 2D tilemap with gravity, block placement/removal, and a single tool tier.
>
> **Fastest way to try the Ren'Py demo**: On the repo page, click **Code → Download ZIP**, unzip it, and point the Ren'Py launcher's **Projects Directory** at the `renpy_launcher_demo` folder you just extracted. No command line needed.

## Core Pillars
- **Block-Based World**: 2D grid of block tiles with solid, semi-solid, and background layers; interactable via mining and placing mechanics.
- **Minecraft-Style Physics**: Gravity-driven entities, falling sand/gravel blocks, fluid spread similar to Minecraft water/lava, and momentum-based movement.
- **Terraria Progression**: Tool tiers (copper → iron → etc.), bosses gating biome access, and crafting trees that unlock recipes.
- **Lighting & Day/Night**: Smooth lighting with light-emitting blocks; day/night cycle affecting spawns.

## World Representation
- Tilemap stored as chunked 2D arrays (e.g., 64×64 tiles per chunk) for performant culling and updates.
- Layers per tile:
  - **Foreground**: solid blocks that affect collision.
  - **Background**: decorative or light-transmitting blocks.
  - **Fluid**: water/lava levels with cellular automata updates (finite fluid buckets).
- Chunk save format: binary blobs with run-length encoding for repeated block IDs.

## Physics & Movement
- **Entity Controller**: axis-aligned bounding boxes with step-up logic, friction, jump buffering, and coyote time for responsive platforming.
- **Gravity & Terminal Velocity**: adjustable per-difficulty; falling damage scales with velocity.
- **Block Physics**: sand/gravel fall when unsupported; pistons-style pushers move blocks along grid.
- **Fluids**: Minecraft-like spreading with depth values (0–7); sources regenerate until blocked.

## Building & Mining
- **Tools**: pickaxes, axes, hammers with durability and speed; mining time depends on tool tier and block hardness.
- **Placement**: ghost previews; smart cursor to place along surfaces; shift-key for precision.
- **Inventory**: 10 hotbar slots + backpack; quick-stack to nearby chests.

## Combat & Progression
- **Weapons**: swords, bows, staves with mana, explosives affecting terrain.
- **Boss Triggers**: crafted summons or world events (blood moon); defeating bosses unlocks new ores and NPCs.
- **NPCs**: merchants move into player-built houses with light, door, and chair; trade UIs inspired by Minecraft villagers but with Terraria-style inventory.

## Lighting
- Tile-based light propagation using breadth-first updates; torches, lanterns, glowstone analogs emit colored light.
- Dynamic light falloff supports shader-based smooth interpolation for a pixel-art aesthetic.

## Rendering Style
- **Art Direction**: pixel-art sprites with voxel-like block edges; biomes themed after Terraria but with Minecraft palette.
- **Camera**: 2D side-view with parallax backgrounds; screen shake for explosions.
- **UI**: minimalistic, grid-based inventory and crafting book; recipe search.

## Technology Stack (Suggested)
- **Engine**: Godot 4 or Unity 2D URP; or custom web implementation with WebGL/Canvas.
- **Scripting**: C# (Unity) or GDScript/C# (Godot); web build uses TypeScript + WASM physics.
- **Networking**: Deterministic lockstep for co-op; chunk delta sync for world edits.

## Milestones
1. **Prototype Physics**: AABB controller, gravity, jumping, block collision, falling sand.
2. **World Editing**: Mining/placing blocks with inventory; chunk save/load.
3. **Fluids**: Spread simulation with source blocks and buckets.
4. **Lighting**: Day/night cycle plus dynamic light propagation.
5. **Combat & NPCs**: Basic enemies, weapon swings/projectiles, NPC housing.
6. **Progression**: Crafting trees, boss triggers, biome gating.

## Testing Strategy
- Unit tests for block update rules (sand fall, fluid spread).
- Snapshot tests for chunk serialization/deserialization.
- Playtest scripts for movement responsiveness and mining timings.

## Open Questions
- Should terrain be fully destructible or protect certain structures?
- How to balance Terraria-style verticality with Minecraft block shapes?
- Do we allow 3D camera rotations for showcase modes while keeping 2D gameplay?

This roadmap provides a foundation for implementing the requested gameplay blend while fitting into a voxel-inspired aesthetic and physics model akin to Minecraft.
