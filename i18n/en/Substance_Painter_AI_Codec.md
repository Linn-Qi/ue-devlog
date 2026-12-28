<!-- language-switch:start -->
<p align="right">
  <a href="Substance_Painter_AI_Codec.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/Substance_Painter_AI_Codec.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../Substance_Painter_AI_Codec.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

<a id="substance-painter-ai-codec"></a>

# Code-assisted Painter material workflow

<a id="2026-11-26--旧石灰灰泥与-painter-python-工作流"></a>

## 2026-11-26 · Weathered Lime Plaster and the Painter Python Workflow

The goal was realistic aged plaster for the classroom walls, ceiling, and beams. The reference had pale gray/off-white remnants of a finish coat, warmer gray exposed substrate, elongated trowel marks, and fine sandy pores visible mainly at close range. This case used Substance 3D Painter 12.2.0 on Windows. The test texture set appeared in the UI as `ROOM_Ceili...`, at 2048 × 2048.

<a id="从参考图到填充层"></a>

## From Reference Images to a Fill Layer

1. Give the AI two images: a material reference and a Painter screenshot showing the texture set, layers, and viewport. Specify the target surface, intended scale, and realistic appearance.
2. The first version used external Python to generate tileable Base Color, Roughness, and 16-bit Height maps. The 4096 × 4096 PNG bit depth and tiling edges were generated and checked externally. This check covered texture generation only.
3. To avoid a terminal, dependency installation, and manual file transfers, the code was rewritten using the standard library for direct pasting into Painter's Python console. The actual console version used 2048. It was a separate rewrite; the external version's 4K checks cannot be transferred to it automatically.
4. Select the target texture set and check the Base Color, Roughness, and Height channels. The script imports the PNGs as Texture resources into the current project, creates `Weathered Lime Plaster` at the top of the layer stack, binds the channels, and uses triplanar projection. If a Metallic channel exists, set the plaster to nonmetallic.
5. First inspect the exposed-substrate proportion and projection scale in the Base Color view, then use side lighting in the material view to judge actual relief. Confirm the active texture set and layer name before continuing to avoid duplicate fill layers.

<a id="故障记录"></a>

## Failure Log

| Symptom | Cause and handling |
| --- | --- |
| `This method can't be called from a ScopedModification`, with the stack pointing to `set_selected_nodes` | The script selected the layer inside a batch-modification block. Layer creation and channel settings had already reached the final stage; the material layer was confirmed to exist. Move `ls.set_selected_nodes([layer])` outside `with ls.ScopedModification(...)` next time. If the layer already exists, select it manually or outside the block. |
| The viewport showed mottling, but both Save and Save As failed | The log first reported that `ResourceImage` could not load `.../Temp/painter_lime_plaster_.../LimePlaster_Roughness.png`, followed by an inability to serialize an empty surface. A Height read error was also seen later. Exiting `TemporaryDirectory` deleted the source images, which Painter still needed when saving. |
| The recovery script could not find `make_lime_plaster` | The old function was absent from the current console namespace. Recovery code should be self-contained, including all imports, functions, and an entry point, so it works in different console execution contexts. |
| Recovery reported `NameError: name 'struct' is not defined` | During multiline `exec` in the console, nested functions did not get top-level imports from the expected scope. The successful version placed `struct`, `zlib`, and `Path` inside the entry function and used `exec(code, {})` to give the code a consistent global namespace. |

<a id="保存失败时的恢复顺序"></a>

## Recovery Order When Saving Fails

1. Click Cancel in the close dialog to keep the current project open. Open Log, find the first `ResourceImage` error preceding the failed save, and record its filename and full path.
2. Prefer restoring the original PNG to the **original path** shown in the log. If generation records exist, reuse the original generator, resolution, seed, and wear. This case's console version used 2048, seed 41, and wear 0.48. The external and console algorithms differ.
3. If the original images cannot be recovered immediately, write valid PNGs only for missing files in that original directory. This case used 2048² placeholders: RGB 8-bit Base Color, grayscale 8-bit Roughness, and grayscale 16-bit Height. Existing files were retained. Roughness was about 0.82 and Height was mid-gray. Keep existing layers and resource bindings, then Save As a new `.spp`.
4. The **verified result** was that the user could save the project after restoring placeholder PNGs. Plaster detail in those placeholder channels still needed recovery. Next, generate the final PNGs in a permanent directory, rebind the existing fill layer, save, and reopen a copy to check channels and logs.

In future, put generated files in a permanent writable project resource directory. Retain the source files, and use the saved copy to verify closing, reopening, and saving again. A pattern appearing in the viewport is only the first step; validation also requires all three channels to remain readable and the project to save and reopen.

<a id="材质为什么会显得像橡皮泥"></a>

## Why the Material Looked Like Modeling Clay

An early version drove Height with the entire exposed-substrate mask, making the white beam look inflated in the light. Most mottling in the reference should come from Base Color. Shallow exposure can have a small roughness difference; height should mainly describe thin peeling edges, fine scratches, and sandy pores.

In Painter, first lower the `Weathered Lime Plaster` **Height channel opacity** to 0% and examine the same white beam, then gradually add it back from about 10%. If bulging remains, check Height and Normal in the underlying V07 layers individually. If the silhouette is already flat and hard but the color still resembles camouflage, adjust gray/off-white transitions, patch shapes, and scratch direction. Designer could separately control broad exposure, trowel marks, and microscopic pores, then supply aligned PBR channels for projection in Painter. That division of work is a proposal for the next round; Designer implementation was not performed here.

<a id="交给下一个-ai-的协作约定"></a>

## Collaboration Rules for the Next AI

- Default to self-contained code that can be pasted directly into the SP Python console. Put imports inside functions, provide an explicit entry point and parameters, and avoid dependence on previously run scripts, an external terminal, or third-party packages.
- The operator selects the texture set, executes the script, saves, and supplies logs in Windows Painter. The AI proposes minimal repairs based on the actual failing line and explains which files, resources, and layers will be created. Record generated-script checks, execution inside Painter, and save validation separately.
- After an error, first identify how far execution reached. If selection failed, check the existing fill layer. If saving failed, trace resource errors before the serialization error. Do not default to running the generator again.
- Let the AI see the material reference, current viewport, and logs together. Useful feedback includes “the white beam looks padded under side light,” “Base Color is normal and the bulge disappears with Height off,” or “Save As still reports a Roughness PNG read failure.”
- Repository logs use generic paths and displayed texture-set names. Use the actual current Painter log path during recovery.

[Adobe Painter Fill-Layer and Projection API](https://experienceleague.adobe.com/en/docs/substance-3d-dev/painter-python/api/substancepainter-package/layerstack-module/layers-and-effects/fill)
