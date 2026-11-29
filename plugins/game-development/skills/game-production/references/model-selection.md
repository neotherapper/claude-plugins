# Model selection and verification

Choose by the deliverable and the data permitted on the route. Check price and availability for the exact model, account and harness when using a free service.

| Deliverable | Route | Evidence to require |
|---|---|---|
| Short barks, tooltip alternatives, playtest-note extraction, simple screenshot observations | On Apple hardware, try `SystemLanguageModel` when Apple Intelligence and the needed language and modalities are available. Query the runtime. | Preserve source facts and verify accepted output. Use authored fallback for unsupported languages, unavailable models or runtime failures. |
| A small helper, one-file review or planned negative cases | Try a configured free coding route that has passed a file read and continuation in this harness. | Check exact path or fixture, returned model and observed usage. Run the affected tests independently. |
| Multi-file gameplay, compatibility, graphics or production changes | Use the main coding agent with the actual repository tools. Optionally delegate one bounded review. | Run the game's established tests and relevant build, fixture, replay and visual checks. |
| A playable browser 3D scene | Use a coding agent to work in the existing renderer and iterate in the actual browser. AA-3D is a shortlist for interactive Three.js coding. | Exercise real controls and inspect at gameplay scale. Measure performance with appropriate tools. |
| An actual 3D prop or editable mesh | Use procedural Blender or a dedicated model that exports meshes. Keep concept art, splats, generated scene code and meshes distinct. | Verify provenance and applicable rights, then inspect topology, UVs, scale, materials and import. |

## Apple Foundation Models

Start with `SystemLanguageModel.default.availability`. On macOS 27 inspect `variant`, `contextSize`, `capabilities`, and `supportsLocale` for the intended language. An SDK alone cannot establish the running model's availability. Test one synthetic example and keep it within context. Use Guided Generation for structured candidates and expose only the minimum app-owned tools. Validate field values against the game or captured evidence. The Swift SDK is a native API, so use a separate local authoring tool for a web game. Apple’s Private Cloud Compute and third-party on-device model packages are separate backends with their own availability. [Apple framework](https://developer.apple.com/documentation/foundationmodels) · [Apple guidance on suitable tasks](https://developer.apple.com/documentation/foundationmodels/generating-content-and-performing-tasks-with-foundation-models) · [Apple game sample](https://developer.apple.com/documentation/foundationmodels/generate-dynamic-game-content-with-guided-generation-and-tools)

## Free coding routes and benchmarks

Use the project's current verified model list if it has one. In the Nikai Knowledge Vault, look up `current-free-inference-status.md` for exact client checks and `game-development-model-selection.md` for dated game applications. For other projects use provider-owned catalogs and account usage evidence. Avoid default model substitution on free-only tasks. If a route times out or hits quota, keep the observation and choose another verified route within the user's constraints. Send only the minimum authorized input. Label invocation, price and result quality as separate observations.

For coding, compare the tested model, harness and effort in the [Coding Agent Index](https://artificialanalysis.ai/agents/coding-agents). For interactive scenes see [AA-3D](https://artificialanalysis.ai/evaluations/aa-3d). Check cost and availability separately through provider terms or a pricing index. Validate the final change in the real game, even when a model has benchmark coverage for a similar task.
