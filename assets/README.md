# Original game artwork

These assets were generated for this project with the built-in image_gen tool on 2026-11-27. No third-party franchise art was downloaded. The human explorer, orange/purple beetle and meadow scene are original generated artwork, inspired by the general classic platform-adventure genre.

- images/meadow-background.png: 1672×941 opaque illustrated backdrop, scaled once to the 960×540 game window.
- images/adventure-sprites.png: 1536×1024 transparent 3×2 atlas. Top row: idle, run A, run B. Bottom row: jump, beetle A, beetle B. Runtime loader trims each cell's alpha bounds and caches 40×56 explorer / 36×32 enemy surfaces.
- Terrain, hearts, spinning coins, flag/door and projectile glow are drawn in Pygame. No external font dependency; Pygame's bundled default font is cached.

Art is presentation only: collision geometry and gameplay constants are unchanged. The background's decorative cottages/hills/trees are not collidable surfaces; textured grass blocks are the playable geometry, and the left pit is explicitly darkened.

## Generation mode

Built-in image_gen, no CLI/API fallback or external asset subscription. Selected PNGs are copied into the repository; the game never depends on their original generation paths. Preserve PNG alpha; the sprite preview's dark colored transparent pixels are not an opaque background. Asset provenance is recorded here; no legal exclusivity claim is made for generated images.

## Exact background prompt

Use case: illustration-story
Asset type: background for a 960x540 side-scrolling Python platform game, landscape 16:9.
Primary request: Original, polished classic platform-adventure meadow scenery with a welcoming blue sky, rounded clouds, distant teal mountains, rolling green hills, small woodland cottages and tiny flowers. Cheerful hand-painted 2D game art with crisp readable silhouettes, layered atmospheric depth and warm sunlight. Fixed side-on camera.
Composition: horizon near 55 percent height, quieter light blue sky in top 20 percent for game HUD. Distant scenery only: no foreground ground strip, no floating platforms, no characters, no enemies, no coins, no HUD, no text. The application draws interactive terrain over this background; keep central lower play area visually calm. No recognizable franchise characters, logos or watermarks. Wide 16:9 landscape.

## Exact sprite-atlas prompt

Use case: illustration-story
Asset type: production sprite atlas for a friendly 2D platform game. Transparent background, exactly a 3-column by 2-row grid of six equally sized cells, landscape 3:2, no grid lines.
Primary request: Original charming hand-painted cartoon game sprites, crisp clean outlines and readable at small size. All sprites isolated on genuine transparency, centered within their own cell with generous empty margins. No shadows on ground, no text or numbers.
Character: an original human woodland explorer, warm tan skin, mustard-yellow short cap, dark hair, turquoise jacket, red scarf, navy trousers, brown boots, friendly expressive face. Side-on facing RIGHT, full body. Consistent identity, scale, and feet baseline across the four explorer cells.
Cell positions precisely: top-left explorer idle standing; top-middle explorer run pose left leg forward; top-right explorer run pose right leg forward; bottom-left explorer airborne jump knees bent scarf trailing. Bottom-middle an original small orange woodland beetle enemy with a purple armored shell, six short dark legs, two expressive eyes, facing RIGHT, walk pose 1. Bottom-right the identical orange/purple beetle walk pose 2 with alternate legs. Beetles occupy their own cells with no explorer present. No cell contains two sprites. Avoid known franchise characters, letters, logos, watermarks or scenery. Every sprite entirely inside its cell, no edge clipping.

