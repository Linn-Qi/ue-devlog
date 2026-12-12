<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/unreal/2026-12-11-ceiling-hardlight/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/unreal/2026-12-11-ceiling-hardlight/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="ue5-教室天花板彩云与-ps-强光混合讨论整理"></a>

# UE5 classroom ceiling clouds and PS Hard Light blending: discussion record

- Compilation date: 2026-12-12
- Record type: technical research, visual-goal explanation, and a proposed approach awaiting implementation
- Current status: not implemented in a UE / Painter project; UE rendering acceptance has not been completed
- Scope: document the design rationale and verification limits from the earlier discussion; this does not indicate that material assets, code commits, or final visual results already exist.

<a id="1-用户参考图与视觉目标"></a>

## 1. User reference image and visual goal

According to the earlier conversation, the user took a Photoshop reference effect as the direction and wanted to overlay colored clouds or a cloud-like color texture on the deformed ceiling of a UE5 classroom using “Hard Light,” bringing the ceiling’s colors, light–dark relationships, and contrast close to the PS-edited image.

This goal contains two requirements that need separate assessment:

1. Implement Hard Light blending between the clouds and the ceiling’s surface color in the 3D scene while preserving the scene’s lighting and spatial relationships.
2. Get as close as possible to the final appearance of the PS reference; if strict agreement is required, further distinguish the material stage from final-image compositing.

The source reference image was not reopened in this round of discussion, and no color sampling, resolution checks, or pixel comparisons were performed. This document therefore does not invent specific reference colors, layer opacity, cloud-pattern layout, camera parameters, or an achieved degree of similarity.

<a id="2-已提供的解释与方案"></a>

## 2. Explanations and approaches already provided

The meanings of the Hard Light inputs, calculation rules, and UE material-node connections were explained earlier, and the relevant official documentation was checked. The main proposed path is to apply Hard Light blending to the original Base Color and cloud texture in the ceiling’s ordinary surface material, then control its coverage and amount with a mask and strength value.

This is a material proposal. No actual UE material was generated or modified, and the approach was not applied to the classroom scene.

<a id="21-hard-light-的输入与公式"></a>

### 2.1 Hard Light inputs and formula

Let:

- `A`: the underlying color, corresponding to the original ceiling material’s Base Color.
- `B`: the upper blend color, corresponding to the cloud texture.
- `H`: the Hard Light output.

Calculate separately for each RGB channel:

```text
如果 B <= 0.5：
    H = 2 * A * B
否则：
    H = 1 - 2 * (1 - A) * (1 - B)
```

The threshold comparison uses the upper `Blend` input `B`, not the underlying `Base` input `A`. Swapping the inputs may change the result.

The `0.5` in the formula is the midpoint in the space of the color values used in the calculation. Texture sampling and color-space conversion must not be ignored when discussing differences between the PS and UE results.

<a id="22-ue-材质节点建议"></a>

### 2.2 Suggested UE material nodes

Use the ceiling’s ordinary `Surface / Default Lit` material as a starting point, with the following node relationships:

```text
原天花板 Base Color ────────────────┐
                                  ├─ Blend_HardLight ────┐
彩云纹理 RGB ──────────────────────┘                      │
                                                        ├─ Lerp ── Base Color
原天花板 Base Color ──────────────────────────────────────┘

遮罩 * 强度 ── Saturate ── Lerp Alpha
```

The corresponding connections and parameter meanings are:

| Node or input | Suggested content |
| --- | --- |
| `Blend_HardLight.Base` | Original ceiling Base Color, from the original color texture or an existing color calculation |
| `Blend_HardLight.Blend` | Cloud color texture RGB |
| `Lerp.A` | Original ceiling Base Color |
| `Lerp.B` | `Blend_HardLight` output |
| `Lerp.Alpha` | `saturate(Mask * Strength)` |
| Material `Base Color` | `Lerp` output |

```text
Alpha = saturate(Mask * Strength)
FinalBaseColor = lerp(A, HardLight(A, B), Alpha)
```

`Alpha = 0` preserves the original color, and `Alpha = 1` uses the full Hard Light result. The mask controls coverage, and strength controls the amount of blending. If implemented later, the cloud texture, strength, UV scale, and offset can be exposed as material-instance parameters for adjustment against the reference.

Here, `Blend_HardLight` is a material function, not the `Blend Mode` in the material Details panel or a light type. In this approach, `A` is surface-color data, not the final image already containing shadows, reflections, and exposure.

When changing only color, the existing normal, roughness, and other material connections can be retained. Whether other material properties need to change should depend on the specific reference and project state. No actual changes to those properties were made earlier.

<a id="23-emissive-的处理建议"></a>

### 2.3 Suggested treatment of Emissive

Keep `Emissive Color` at zero initially and first determine whether Base Color blending, scene lighting, and exposure can achieve the goal. Adjust Emissive separately only if the user actually needs the clouds or ceiling to emit light.

Emissive cannot be treated as a color-brightening button with no other effects. In Path Tracer, emissive materials can contribute to scene lighting, changing indirect light and the colors of surrounding surfaces. The required emission strength for this scene was not measured, and emissive noise, bounce lighting, and render convergence were not verified, so there are no accepted values to record.

<a id="3-ps-最终像素与-ue-表面颜色的区别"></a>

## 3. PS final pixels versus UE surface color

When colored clouds are overlaid on an already rendered image in PS, the underlying pixels usually already contain lighting, shadows, reflections, exposure, and previous image processing. Hard Light blending acts directly on those image values.

Base Color in a UE material is instead a surface-color input. After Hard Light blending is applied to Base Color, the result must still participate in material shading and pass through scene lighting, exposure, tone mapping, and other steps before becoming the final displayed pixels.

Consequently, a blend mode with the same name or the same mathematical expression does not by itself imply that the final rendering will match the PS reference pixel for pixel. Two acceptance goals must be distinguished:

- If the goal is a similar cloud-colored surface effect within the 3D scene, prioritize verification of the surface-material approach above.
- If the goal is strict reproduction of the Hard Light overlay applied to the finished image in PS, further assess a final-render compositing workflow and match the layers, masks, and color-processing conditions.

Color space is another source of differences. The PS document’s color space, bit depth, and blending-gamma settings may differ from UE texture decoding, linear material calculations, and final output processing. Do not assume that all PS documents blend in the same space, or simply disable sRGB on a color texture to force numerical agreement in the formula.

If precise matching is needed later, record the reference PS document settings, texture import settings, exposure, and output color processing, then perform controlled comparisons. Those checks were not completed here, and no color-space conversion nodes were implemented.

<a id="4-pt-的含义尚待对应到具体软件"></a>

## 4. PT still needs to be identified as a specific application

In the discussion available for this round, `PT` could mean UE Path Tracer or Substance 3D Painter. Two conditional paths were provided earlier without assuming that the abbreviation definitely referred to either one.

<a id="41-如果-pt-指-ue-path-tracer"></a>

### 4.1 If PT means UE Path Tracer

Use the color-calculation path in the ordinary surface material described above. The UE online Path Tracer documentation consulted earlier lists support for `Default Lit`, `Unlit`, and Emissive Materials, providing a documented basis for this direction.

That basis only indicates that the proposed direction is feasible; it does not mean the user’s specific UE minor version, model type, material assets, or animation-rendering settings have been verified. Shading, deformation display, and final output in the actual project still need separate checks.

Outdated blanket claims must also be avoided: the online support table consulted earlier lists Light Functions as supported and identifies a related switch for colored Light Functions. This document does not use that as a recommendation to switch to Light Functions, nor does it record “Path Tracer does not support Light Functions” or “Path Tracer does not support post-processing.” Specific features must be checked individually against the user’s version.

<a id="42-如果-pt-指-substance-3d-painter"></a>

### 4.2 If PT means Substance 3D Painter

The earlier conditional suggestion was to use Hard Light on the Base Color channel of the cloud layer, controlling the effect with that channel’s opacity and a mask; disable or retain other channels that do not need changes as appropriate. Then export the Base Color texture and use it in UE.

This is an alternative workflow description. No Painter project was opened; the interface location, layer settings, export preset, and exported textures for a specific version were not verified; and no textures were reconnected in UE. The intended application and version must still be confirmed before implementation.

<a id="5-变形天花板与稳定-uv"></a>

## 5. Deformed ceiling and stable UVs

The texture-coordinate approach must be chosen according to whether the ceiling is a static deformed shape or moves and deforms over time.

If the clouds should remain attached to a moving or deforming ceiling, first check whether the model has usable UVs that are correctly carried with the geometry. If the project uses Alembic / Geometry Cache, check the UVs in both the source file and import result instead of assuming texture stability from the asset type alone.

The UE official documentation checked earlier explicitly states that `WorldAlignedTexture` projects textures in world space. Animated objects may move underneath the texture and produce texture “swimming.” It therefore does not directly guarantee that the clouds will remain attached as the ceiling deforms. If the ceiling is only a static deformed shape, world-space projection can be assessed in relation to seams, stretching, and visual needs.

These are coordinate-selection suggestions. The actual mesh, UV channels, topology, Alembic cache, and deformation method were not inspected here, and no UV repair or texture-swimming test was performed.

<a id="6-实际完成状态与验证边界"></a>

## 6. Actual completion status and verification limits

| Item | Status |
| --- | --- |
| Explain the Hard Light input relationships and per-channel formula | Provided |
| Propose the `Blend_HardLight + Lerp + mask/strength` node approach | Written proposal provided |
| Explain PS finished-image blending versus UE Base Color blending | Provided |
| Explain the two possible meanings of PT | Conditional explanation provided; meaning not confirmed in this round of discussion |
| Check UE online documentation for blending functions, world projection, and Path Tracer | Documentation research completed |
| Open or inspect a UE / Painter project | Not performed |
| Create or modify materials, textures, UVs, Blueprints, or rendering configuration | Not performed |
| Connect the nodes to the classroom ceiling and save material assets | Not performed |
| Test texture attachment during animation or deformation | Not performed |
| Run a Path Tracer render or compare against the reference | Not performed |
| Complete UE project acceptance | Not completed |
| Submit actual UE material implementation code | Not performed; this document only archives the proposal |

There is no local UE project, material asset, test output, or render-comparison image serving as implementation evidence for this work. This file is a discussion record, not a project implementation artifact.

The development log can say: “Visual goals, material-blending design, and official documentation research completed; implementation and acceptance in the actual UE project remain pending.” Existing evidence does not support “ceiling Hard Light blending implemented,” “PS reference effect achieved,” or “validated with Path Tracer.”

<a id="7-后续实施与验收建议"></a>

## 7. Suggested next implementation and acceptance steps

The following are suggested to-dos and have not been executed:

1. Confirm the specific meaning of `PT`, the software version, and whether the reference goal is a similar surface appearance or a strict final-image match.
2. Inspect the ceiling material, UVs, geometry type, and deformation method; select texture coordinates that meet the attachment requirement.
3. Connect the blending function and mask parameters in the actual material, verify Base Color first, and then assess Emissive according to visual needs.
4. Fix the camera, lighting, exposure, and output conditions; render the same view as the PS reference and compare color, contrast, and coverage.
5. If animation or deformation is present, check texture attachment, stretching, and seams at multiple times, then record the actual asset paths, settings, and acceptance results.

<a id="8-参考文档"></a>

## 8. Reference documentation

- [Epic: Blend Material Functions](https://dev.epicgames.com/documentation/en-us/unreal-engine/blend-material-functions-in-unreal-engine): the Base / Blend inputs of `Blend_HardLight` and the rule based on the Blend color.
- [Epic: Texturing Material Functions](https://dev.epicgames.com/documentation/en-us/unreal-engine/texturing-material-functions-in-unreal-engine): world-space projection in `WorldAlignedTexture` and the explanation of possible texture swimming on animated objects.
- [Epic: Path Tracer](https://dev.epicgames.com/documentation/en-us/unreal-engine/path-tracer-in-unreal-engine): material and feature support tables, the lighting contribution of emissive materials, and related controls.
- [Adobe: Photoshop blend modes](https://helpx.adobe.com/photoshop/using/blending-modes.html): how Hard Light brightens or darkens according to the blend color on either side of 50% gray.

These are the online documentation links used in the earlier research. Online documentation may change with product versions and has not been checked feature by feature against the user project’s specific UE5 / Painter version. The Painter alternative is also not recorded here as a project-validated feature result.

