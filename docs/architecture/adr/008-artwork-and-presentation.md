# ADR-008 — Original artwork and cached presentation

Date: 2026-11-27. Status: implemented in Milestone 12; accepted through owner milestone confirmation.

Context: the owner requested real characters and scenes with the feel of a finished classic platform game. Existing rules and collision dimensions were already tested.

Decision: ship original generated meadow and explorer/beetle sprite PNGs locally. GameArt owns cached image/font resources and simulation-time animation; HUD owns text/cards; Renderer composes them from read-only values. Terrain/coins/hearts/flag remain code-drawn. Do not change model geometry to fit an image: normalize atlas frames to existing entity bounds. Keep exact prompts/provenance with the assets.

Alternatives: remote assets would add availability/permission dependencies; placeholder rectangles would not meet the requested polish; generated screen images alone would not create playable characters. A monolithic renderer would mix atlas loading, styling and UI layout.

Consequences: reproducible offline runtime with no new dependency and a readable teaching structure. Decorative landscape is not collision geometry. Small sprites necessarily lose some source detail. The source atlas and prompts allow future art iteration. Simulation-time animation remains frozen in terminal states. Sound and scrolling require separately scoped future work.
