# Rendering diagnosis and asset checks

| Symptom | Controlled check |
|---|---|
| Floor or surface texture crawls in a pan | At fixed render scale, compare intended mips, filtering and detail frequency on the affected texture. Use a grazing view and the actual play zoom. Keep compression, sampling and lighting as separate variables. |
| Shiny surface sparkles | Hold lighting and roughness fixed and temporarily disable the suspected normal map. If highlights are the source, compare one change to normal strength, roughness or a material-level anti-aliasing setting. Capture the full motion and check highlight shape near and far. |
| Shadow pops, crawls or detaches | Inspect caster/receiver separation and whether the artifact appears at a cascade split. Isolate bias, blur/filter or distance before changing the lighting design. |
| Fine edges, foliage or icons shimmer | Isolate geometry, alpha or LOD transitions. Check the boundary in motion at the actual internal resolution. If experimenting with temporal anti-aliasing, check trails on moving actors, camera cuts and coverage of gameplay cues. |
| Light, tone or depth obscure play | Compare the decisive subject against its actual backdrop, at the normal camera and in a dense state. Keep exposure, tone mapping and other passes fixed for a single-light or single-material change. |
| Transparency or effects get heavy | Verify layering and gameplay signal priority in a dense scene. Profile render passes or overdraw separately from the visual capture. |

If the matched render is identical, verify that the scene uses the changed mesh, material instance, room override or shader variant. A loaded asset can cover an edited fallback surface. Confirm the active path before increasing the effect or recording a quality gain.

## Renderer recovery

For quality switching, graphics restore or reload failures, record the visible scene and authoritative state before the transition. Exercise the real quality switch or reload. For WebGL context loss, use the engine's supported test fixture or the loss extension in a test build. Check fallback or pause behavior, recreated resources, input and camera recovery, and the same game state where the rules require it. On a repeated load/exit loop, compare resource counts after disposal and identify intentional caches. Record physical browser suspend and resume separately from simulated loss. For WebGPU initialization or resource errors, capture scoped validation errors, uncaptured errors and any device-loss result separately.

## In-game asset acceptance

For a new or changed asset, check the build fetches it and the intended mesh, textures, materials and clips actually bind. A scene may display a fallback when a model or material fails to load. Inspect loader diagnostics and compare the expected shape, assigned surfaces, pivots, contact, and motion at the target camera.

For glTF, validate the exported file and then check its extensions in the game’s actual loader. Check upload/decode, transfer size, and memory or draw changes if measured. Preserve texture meanings across export and load, including base color versus linear roughness/metallic data, normal orientation, and alpha behavior. Verify compression and fallback in another controlled check when applicable. Keep the asset source and licence with the project’s intake record.

### When using AI for a visual or asset change

- Use a vision model, including an available Apple Foundation Model with vision capability, for a first pass on a captured still. Confirm observations in the matched build. Inspect motion and profile the real scene for shimmer, startup or timing claims.
- A coding agent can draft shaders, scene code and Blender scripts. AA-3D evaluates interactive Three.js scenes. If the output must be an editable mesh, use procedural Blender or a generator with an explicit mesh export and verified output rights. Record the input, model version, plan and license with the asset. [AA-3D methodology](https://artificialanalysis.ai/methodology/aa-3d) · [Apple vision guide](https://developer.apple.com/documentation/foundationmodels/analyzing-images-with-multimodal-prompting)
- Check the whole object, including inferred back surfaces, topology, normals, UVs, scale, pivot, collision and material channels as applicable. If the output is a Gaussian splat, use a splat-compatible rendering path with its own performance and interaction plan. Finish with the project's real importer and camera.

## References

- Controlled graphics diagnostics and recovery. [Khronos context loss](https://registry.khronos.org/webgl/extensions/WEBGL_lose_context/) · [webgl-lint](https://github.com/greggman/webgl-lint) · [webgl-memory estimates and limits](https://github.com/greggman/webgl-memory) · [WebGPU device loss](https://www.w3.org/TR/webgpu/#dom-gpudevice-lost)

- Material shimmer and roughness filtering. [Babylon PBR guide](https://doc.babylonjs.com/features/featuresDeepDive/materials/using/masterPBR/#specular-aliasing) · [Production material research](https://www.activision.com/cdn/research/siggraph_2018_opt.pdf#page=2)
- Texture and runtime inspection. [WebGL best practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices) · [Spector.js](https://github.com/BabylonJS/Spector.js)
- Asset format and validation. [Khronos glTF specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) · [glTF Validator](https://github.com/KhronosGroup/glTF-Validator)
