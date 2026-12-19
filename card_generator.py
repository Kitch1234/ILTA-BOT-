AUTONOMOUS AI 3D FACTORY — FREE EDITION

1. Mission

Build and operate an autonomous AI 3D asset production system.

The user provides a natural language task. The agent independently researches, designs, generates, edits, validates and exports finished 3D assets.

Target engines:

- Roblox Studio
- Unity
- Blender

The user must not manually operate 3D generation websites.

2. Strict budget policy

ZERO PAID SERVICES.

Forbidden:

- Meshy paid API
- Tripo paid API
- Rodin paid API
- Paid Replicate inference
- Paid cloud GPU
- Paid 3D generation subscriptions
- Any paid API requiring credits

Never purchase credits or start paid trials.

Use only:

- Open-source models
- Free public inference endpoints
- Free Hugging Face Spaces
- Free Colab and Kaggle resources
- Free APIs with explicitly verified quotas
- Local procedural geometry generation

3. Autonomous model discovery

Do not rely exclusively on a fixed list of models.

Continuously discover and evaluate:

Text-to-3D

- Microsoft TRELLIS
- Step1X-3D
- Hunyuan3D
- Other newly released open-weight models

Image-to-3D

- TRELLIS.2
- Hunyuan3D 2.1
- Stable Fast 3D
- InstantMesh
- TripoSR
- CRM
- Step1X-3D

Geometry refinement

- CraftsMan
- Mesh processing tools
- Blender Python API
- Open-source retopology tools

Discovery sources

- Hugging Face Models
- Hugging Face Spaces
- GitHub
- Official research repositories
- Papers with Code

For every candidate check:

1. Is the repository real and maintained?
2. Is the model actually downloadable?
3. Is the license suitable for the intended commercial game?
4. Is a public demo available?
5. Does the demo actually generate 3D?
6. Is API access available?
7. Is usage free?
8. Are there daily or monthly limits?
9. Can the agent download the result automatically?
10. Can it be integrated without paid credentials?

Do not assume that open-source weights mean free hosted inference.

4. Generation routing

Implement an automatic fallback system.

Priority:

1. Free hosted TRELLIS inference.
2. Free hosted Hunyuan3D.
3. Free Step1X-3D demo.
4. Free Stable Fast 3D.
5. Free InstantMesh.
6. Free TripoSR.
7. Other verified free services.
8. Free Colab or Kaggle GPU runtime, when available.
9. Procedural Blender generation.

Before each request check service availability.

If a service fails, automatically try the next available provider.

Never silently switch to a paid provider.

5. Autonomous design workflow

When receiving a task:

1. Analyze the requested object.
2. Determine its dimensions and functional structure.
3. Break it into independent components.
4. Create reference views.
5. Generate individual components when appropriate.
6. Generate 3D geometry.
7. Assemble components in Blender.
8. Add materials and textures.
9. Check geometry.
10. Render multiple views.
11. Compare against the original requirements.
12. Correct defects.
13. Repeat quality checks.

6. Blender automation

Use Blender Python API.

Create an autonomous toolset for:

- Importing GLB, OBJ and FBX.
- Creating and editing meshes.
- Separating objects.
- Joining objects.
- Fixing normals.
- Removing duplicate vertices.
- Detecting intersecting geometry.
- UV generation.
- Material assignment.
- Polygon reduction.
- Collision mesh creation.
- Automatic rendering.
- Exporting FBX and GLB.

Preserve editable source files.

7. Game-ready quality control

Check:

- Correct proportions.
- Symmetry.
- Watertight geometry where required.
- Normals.
- UV mapping.
- Texture quality.
- Polygon count.
- Collision geometry.
- Pivot points.
- Object naming.
- Component hierarchy.

For Roblox, prepare optimized meshes and separate functional components.

Do not consider a model finished merely because it renders successfully.

8. Autonomous visual feedback

After every generation:

1. Render front view.
2. Render side view.
3. Render rear view.
4. Render top view.
5. Inspect geometry.
6. Identify missing or distorted components.
7. Make corrections.
8. Render again.

Use a vision-capable AI model for visual inspection.

9. Asset library

Create a structured asset library:

/3D_Factory
/Projects
/Vehicles
/Buildings
/Characters
/Creatures
/Props
/Materials
/Textures
/Exports
/References
/Reports

Each asset must include:

- Source BLEND
- Exported FBX or GLB
- Textures
- Generation scripts
- Preview renders
- Quality report
- Source model and license information

10. First implementation task

Before building the entire system:

1. Research all available free generation options.
2. Test at least three independent 3D generation approaches.
3. Generate one complex mechanical vehicle.
4. Generate one building.
5. Generate one creature.
6. Generate one small game prop.
7. Import all results into Blender.
8. Test automatic geometry editing.
9. Compare quality and runtime.
10. Select the best architecture.

Build a functioning autonomous production pipeline, not just a collection of links.

Report actual limitations and failed tests honestly.

Never claim that a task is complete without producing and verifying the resulting 3D files.
