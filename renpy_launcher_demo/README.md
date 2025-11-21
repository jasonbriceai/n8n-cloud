# Blocky Sandbox Prototype (Ren'Py)

This folder contains a tiny Ren'Py project you can load directly in the Ren'Py launcher to try an interactive prototype inspired by the Terraria-in-Minecraft design document.

## How to run
### Option A: No commands, just download a ZIP
1. Open this repo in your browser (for example on GitHub).
2. Click the **Code** button and choose **Download ZIP**.
3. Open the downloaded ZIP file and drag the folder **`renpy_launcher_demo`** out to your desktop/documents.
4. Open the Ren'Py launcher and click **Preferences → Projects Directory**.
5. Point the Projects Directory at the folder you dragged out (it must contain `game/` and `renpy_launcher_demo.rpy`).
6. The project will appear as **Blocky Sandbox Prototype**. Select it and click **Launch Project**.

### Option B: Make a ZIP with one copy/paste command
1. From the repo root, run:
   ```bash
   zip -r blocky-sandbox-renpy.zip renpy_launcher_demo
   ```
2. Double-click `blocky-sandbox-renpy.zip` to extract it.
3. In the Ren'Py launcher, click **Preferences → Projects Directory** and point it at the extracted folder.

### Option C: Point the launcher at the repo directly
1. Install the [Ren'Py SDK](https://www.renpy.org/).
2. Open the Ren'Py launcher and click **Preferences → Projects Directory**. Add or select the directory containing this repository.
3. The project will appear as **Blocky Sandbox Prototype**. Select it and click **Launch Project**.
4. In the running prototype, use the **Toggle** button to switch between mining and placing dirt. Click tiles to interact, watch the action log update, and press **Reset World** at any time.

## What this demonstrates
- A playable grid with mine/place interactions using Ren'Py screens.
- Minimal inventory tracking (dirt count) with visual feedback via the action log.
- A self-contained starting point for further mechanics from the Terraria/Minecraft design.
