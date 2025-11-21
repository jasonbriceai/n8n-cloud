# Blocky sandbox prototype playable from the Ren'Py launcher.
# It offers a simple grid where you can mine and place dirt blocks to test
# basic interactions inspired by the Terraria/Minecraft mashup design.

default grid_width = 8
default grid_height = 5
default world = []
default inventory = {"dirt": 12, "torch": 3}
default current_mode = "mine"
default hover_coords = None
default action_log = []

author "OpenAI"

init python:
    import renpy.store as store

    def generate_world():
        """Create a tiny world with a dirt floor and scattered blocks."""
        ground_y = store.grid_height - 1
        base = [["air" for _ in range(store.grid_width)] for _ in range(store.grid_height)]

        for y in range(store.grid_height):
            for x in range(store.grid_width):
                if y == ground_y:
                    base[y][x] = "dirt"
                elif y == ground_y - 1 and x % 2 == 0:
                    base[y][x] = "dirt"
        return base

    def tile_symbol(tile):
        symbols = {
            "air": "·",
            "dirt": "■",
            "torch": "✦",
        }
        return symbols.get(tile, "?")

    def append_log(message):
        store.action_log = [message] + store.action_log[:3]

    def toggle_mode():
        store.current_mode = "place" if store.current_mode == "mine" else "mine"
        append_log("Switched to %s mode." % store.current_mode.capitalize())

    def reset_world():
        store.world = generate_world()
        store.inventory = {"dirt": 12, "torch": 3}
        append_log("World regenerated. Inventory refreshed.")

    def apply_action(x, y):
        tile = store.world[y][x]
        if store.current_mode == "mine":
            if tile != "air":
                store.world[y][x] = "air"
                append_log("Mined %s at (%d, %d)." % (tile, x, y))
            else:
                append_log("There was nothing to mine at (%d, %d)." % (x, y))
        else:
            if tile != "air":
                append_log("Cannot place on top of existing %s." % tile)
                return

            if store.inventory.get("dirt", 0) > 0:
                store.world[y][x] = "dirt"
                store.inventory["dirt"] -= 1
                append_log("Placed dirt at (%d, %d)." % (x, y))
            else:
                append_log("Out of dirt to place.")

    def format_inventory():
        dirt = store.inventory.get("dirt", 0)
        torches = store.inventory.get("torch", 0)
        return "Dirt: %d | Torches: %d" % (dirt, torches)


def display_tip():
    return "Hover: %s" % ("none" if hover_coords is None else "%s" % (hover_coords,))


label start:
    $ world = generate_world()
    $ action_log = ["Left click to mine or place based on the selected mode."]

    scene black

    "Welcome to the blocky sandbox prototype!"
    "You can mine or place dirt blocks by clicking on the tiles."

    call screen sandbox

    "Thanks for trying this Ren'Py-hosted prototype."
    return


screen sandbox():
    tag sandbox
    modal True

    frame:
        padding 20
        vbox:
            text "Blocky Sandbox Prototype" size 28 bold True
            text "Mode: [current_mode.capitalize()]" size 20
            text format_inventory()

            hbox:
                spacing 12
                textbutton "Toggle to ["Place" if current_mode == "mine" else "Mine"]" action Function(toggle_mode)
                textbutton "Reset World" action Function(reset_world)
                textbutton "Close Sandbox" action Return()

            null height 10

            grid grid_width grid_height spacing 6:
                style_prefix "tile"
                for y in range(grid_height):
                    for x in range(grid_width):
                        $ tile = world[y][x]
                        textbutton tile_symbol(tile):
                            action Function(apply_action, x, y)
                            hovered SetVariable("hover_coords", (x, y))
                            unhovered SetVariable("hover_coords", None)

            null height 8
            text display_tip()

            frame:
                style_prefix "log"
                vbox:
                    text "Action Log" size 16 bold True
                    for entry in action_log:
                        text entry


style tile_button:
    background "#1f1f1f"
    foreground "#f2f2f2"
    xmaximum 80
    ymaximum 60
    xminimum 80
    yminimum 60
    hover_background "#2c3e50"
    insensitive_background "#333"
    insensitive_foreground "#999"

style log_frame:
    background "#101010"
    padding 10
