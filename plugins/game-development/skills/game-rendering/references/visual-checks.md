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

## In-game asset acceptance

For a new or changed asset, check the build fetches it and the intended mesh, textures, materials and clips actually bind. A scene may display a fallback when a model or material fails to load. Inspect loader diagnostics and compare the expected shape, assigned surfaces, pivots, contact, and motion at the target camera.

For glTF, validate the exported file and then check its extensions in the game’s actual loader. Check upload/decode, transfer size, and memory or draw changes if measured. Preserve texture meanings across export and load, including base color versus linear roughness/metallic data, normal orientation, and alpha behavior. Verify compression and fallback in another controlled check when applicable. Keep the asset source and licence with the project’s intake record.

## References

- Material shimmer and roughness filtering. [Babylon PBR guide](https://doc.babylonjs.com/features/featuresDeepDive/materials/using/masterPBR/#specular-aliasing) · [Production material research](https://www.activision.com/cdn/research/siggraph_2018_opt.pdf#page=2)
- Texture and runtime inspection. [WebGL best practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices) · [Spector.js](https://github.com/BabylonJS/Spector.js)
- Asset format and validation. [Khronos glTF specification](https://registry.khronos.org/glTF/specs/2.0/glTF-2.0.html) · [glTF Validator](https://github.com/KhronosGroup/glTF-Validator)
