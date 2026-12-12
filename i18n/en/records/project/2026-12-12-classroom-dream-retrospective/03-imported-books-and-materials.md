<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/03-imported-books-and-materials.md"><kbd>中文</kbd></a> ·
  <a href="03-imported-books-and-materials.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/project/2026-12-12-classroom-dream-retrospective/03-imported-books-and-materials.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="03120-工程新增书本纸笔与三条外部导入分支"></a>

# 03 | Project 120: Added Books, Stationery, and Three Externally Imported Branches

[Back to Overview](README.md)

**Status: unfinished. Branches and material-overwrite problems were located in project records, but native execution produced empty output, and successful UV/material separation was not accepted.**

<a id="1-换工程后的目标"></a>

## 1. The Goal After Changing Projects

After stopping the previous desk/chair UV round, the author switched to `120.hip`. Existing desk/chair and classroom UVs were relatively normal and needed protection. The new scope concerned books, notebooks, and stationery added for animation: separate merged materials, make UVs usable for texturing, and in particular give the main book areas a little more space for painting.

The user clarified that “pen holder” referred generally to added pens, paper, and other stationery; it did not confirm a node literally named pen holder. The scope was later explicitly narrowed to the **three groups of externally introduced assets** shown in screenshots. These three branches are the final scope; other generators, desks/chairs, and the classroom must not continue to be changed incidentally.

<a id="2-两种不同的书本来源"></a>

## 2. Two Different Sources of Books

The project contains both Python-generated animated books and external FBX files. They cannot be treated as one UV approach:

| Source | Structural Characteristics Read | Risk |
| --- | --- | --- |
| `python1` | A bendable closed book; the algorithm read statically uses fixed topology and an original 4×4 atlas | Actual output still needs checking; already textured UVs must not be arbitrarily rearranged |
| `python2` | A page-turning book with an original 10×10 atlas; generated face count changes with the frame | UVs from one frame cannot be copied to every frame by global vertex index |
| Three external FBX branches | Originally imported objects should have their own face materials, UVs, or hierarchy | Actual file output must be read; internal materials cannot be guessed solely from downstream BOOK names |

Offline mathematical checks of the page-turning book gave face counts of 1852/2094/2592 at frames 1/40/100 respectively. These are offline results for the corresponding generator code, not Houdini runs in the cloud; they show that the algorithm changes topology, rather than constituting native acceptance of the whole animation.

`PEN` and `PAPER` already had their respective `M_PEN` and `M_PAPER` semantics. There was no evidence requiring all these existing classifications to be rebuilt for the new books. In the structure read at the time, `python3` was not connected to the target output and should not be processed merely because of a similar name.

<a id="3-最终指定的三条导入链"></a>

## 3. The Three Finally Specified Import Chains

The table below gives the actual connections identified when reading the uploaded project records. Reuse requires checking the current active network again:

| Branch | External Asset | Main Chain | Merge Entry |
| --- | --- | --- | --- |
| `booookl` | `SM_BookStack_07.FBX` | `transform12 → merge8 → copytopoints9 → BOOK2` | `merge1` input 5 |
| `post` | `SM_PostItContainer_03.FBX` | `transform13 → merge11 → copytopoints10 → MAT_BOOK4 → BOOK3` | `merge1` input 6 |
| `booookl1` | `SM_BookStack_07.FBX` | `transform14 → merge12 → copytopoints11 → MAT_BOOK5 → BOOK4` | `merge1` input 7 |

Node spellings are preserved exactly as in the project; `booookl` and `booookl1` are not typos. The source FBX files were not embedded in the uploaded HIP data, so their actual face-level materials and UVs could not be inspected in the cloud. A saved path existing in the project does not mean the file contents were read.

<!-- 图 09：三条 BOOK 网络；图 10：FBX 原始面材质与 UV -->
> To be added: screenshots fully showing the three inputs, final nodes, and current Merge; also UVs and the material list for one original asset group.

<a id="4-全部变成一个材质的具体线索"></a>

## 4. Specific Clues Behind “Everything Becomes One Material”

Static reading found that some downstream material nodes merged imported sources into `MAT_BOOK_OPEN`, while `BOOK1`/`BOOK2`/`BOOK3`/`BOOK4` also contained classification logic pointing uniformly to `MAT_BOOK1`. This can conceal asset or face-material semantics that originally needed separate identities.

However, distinguish:

- primitive group: a face-group selection that may be used for Face Sets.
- `shop_materialpath`: the material path assigned to a face in Houdini.
- UV island: texture-coordinate layout.
- Painter Texture Set: usually formed from material assignments on the imported mesh.
- UE material slot: also depends on asset type, export, and import mapping.

Changing face-group names alone does not guarantee separate materials in Painter or UE; changing material names alone does not enlarge UV islands. Different `Cd` colors visible in the viewport do not prove that exported face materials are separate.

<a id="5-尝试与失败"></a>

## 5. Attempts and Failures

The first version’s scope was too broad: it tried to read one unified final output and then change both animated and imported books. The native log reported an error very early:

```text
[120] 1/4 读取新增书堆、便签盒的源材质和 UV。
本次未完成，已恢复原接线、未保存。
RuntimeError: 输出为空: /obj/other/clean1
```

The user explicitly pointed out that these were local assets painstakingly cut out, and only the specified assets’ UVs needed fixing; unrelated overall outputs should not be required. The scope was then narrowed to the three import branches, but empty output was still reported and no passing log or actual UV improvement was obtained.

**Empty output means the execution input did not obtain usable geometry in that run; it cannot directly be interpreted as the user not having imported assets.** Screenshots showed the models still in the scene. The real cause requires the current active chain, update mode, source-file state, and errors at each stage; the available material cannot identify one unique cause.

Scripts generated in this round passed syntax checks, atlas-rectangle non-overlap checks, and some mathematical and simulated protection checks. Those cover only script fragments and synthetic data, not successful source FBX reading, Houdini node cooks, Painter material separation, or final export.

<a id="6-uv放大一点需要明确到贴图用途"></a>

## 6. “Enlarge the UVs a Little” Must Be Defined by the Texturing Purpose

If a cover needs a separate design, the main cover should receive a continuous, clearly oriented region with sufficient area. Page edges, spine, and cover can be organized for painting needs; separating every triangle does not in itself make good UVs.

Within one Texture Set, if each book requires individual painting, target islands must not overlap unintentionally; different Texture Sets can each use 0–1. Books of the same type may intentionally share a design, but this should be clearly recorded as reuse rather than independent painting.

Increasing texture resolution, zooming the UV editor, or changing checker scale does not increase a book’s share of the target atlas. Conversely, changing already painted UVs affects existing strokes and requires re-exporting the same mesh and updating/reprojecting in Painter; existing painting cannot be promised to transfer automatically and unchanged.

<a id="7-这一阶段留下的交接"></a>

## 7. Handoff Left by This Stage

Work only on the three confirmed import branches. First obtain each branch’s actual nonempty output and source face materials, then establish preservation/separation rules, and finally handle UVs. Protect desks/chairs, the classroom, original placement, and animation. For any material overwrite, trace whether later BOOK nodes overwrite it again, and verify that the production output actually passes through the repair.

This is only a limited plan for a future renewed authorization. The user has now moved on to plugin and presentation work. This record does not continue running book repairs or describe pending work as implemented.

<a id="8-较早补展方案与-api-失败补充"></a>

## 8. Earlier Unwrapping Proposal and API-Failure Addendum

The [Three-Prop UV Technical Addendum](../../houdini/2026-12-10-new-props-uv/README.md) records prototype Layout, additional unwrapping after reduction, limits of false zero-area detection, and the `typeInfo()` revision. It supplements the implementation history, does not replace this page’s later empty-output and unfinished status, and does not restart the task.

