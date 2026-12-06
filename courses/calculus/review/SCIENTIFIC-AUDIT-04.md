# Native mathematical visualization — pass 4 (2026-12-06)

Implementation basis: public frontend repository TahaMohammadi-platform-FrontEnd-publicSite, tree 2c6df4b74a2484cca5fa3e23cf73ef411f3d16db; src/learning/registry.ts, src/learning/widgets/scene-model.ts, scene.ts, and src/lib/learning/lmd.ts. Existing scene renderer accepts parametric curves, sliders, lines, circles, polygons and a looping clock; the server emits a static accessible SVG. No backend/API or frontend code change made. All geometry is original.

| ID | Mathematical object | Interaction |
|---|---|---|
| ch5-l01-s2 | paraboloid wireframe | yaw and elevation |
| ch5-l07-s2 | F=(-y,x) arrows | static field |
| ch8-l05-s2 | helix with c from preceding plot | yaw, elevation, pitch |
| ch10-l01-s3 | unit sphere mesh | yaw and elevation |
| ch10-l04-s2 | positively oriented disk boundary | animated traversal |
| ch10-l05-s2 | oriented disk and normal | rotation and animated traversal |
| ch10-l05-s3 | closed cube with outward normals | shared rotation |

Orthographic projection uses equal world scaling and two rotations; curves are sampled by the native SVG renderer. Wireframes intentionally do not claim hidden-surface removal, solid shading or full WebGL. For translated helix, height difference remains 2πc. For cube, outward flux is 4 per face, total 24. Static still frames and bilingual alt/caption text included. Shared page variables declared before use; each additional scene has unique id.

Prior pass 3: CI and CMS dry run succeeded. This pass requires fresh CI and CMS dry run, plus browser verification in both locales/themes at desktop/mobile sizes, keyboard range controls, reduced motion and static SVG fallback. No publication or independent review claimed. Course source 85 scenes per locale; 71 lessons, 300 interactive questions and 87 separate exam questions unchanged.
