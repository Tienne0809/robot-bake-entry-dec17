// A friendly robot trying to bake bread — one-image entry.
// The artwork (entry.png, 1024x1024) is drawn deterministically by draw.py:
// a chef-hatted robot in a warm kitchen, oven glowing behind it, holding a
// tray with a golden scored loaf toward the viewer. Run: python3 draw.py
export const entry = {
  image: "entry.png",
  width: 1024,
  height: 1024,
  subject: "a friendly robot trying to bake bread",
  generator: "draw.py",
  caption: "FRESH BREAD, BAKED WITH LOVE",
} as const;

console.log(`${entry.subject}: ${entry.image} ${entry.width}x${entry.height}`);
