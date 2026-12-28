<!-- language-switch:start -->
<p align="right">
  <a href="Material.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/Material.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../Material.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

<a id="focal-detail-dec09-11"></a>

## Focal-asset refinement, warm/cool colour and final images

[Full process and 22 screenshots](records/environment/focal-detail-and-color-finishing/README.md) — Camera- and lighting-based door/chair detail, UE colour mixing, reported commercial authorization of reused models, book-logic reuse, failed UV edits, a Resolve smile, red-bag colour contrast and Impressionist texture direction. Final selections do not override other unresolved technical issues.


<a id="lookdev-nov23-28"></a>

## November environment art: texturing and materials

[Full process and 15 historical screenshots](records/environment/texturing-and-look-development/README.md) — Painter collage, UV/material-slot checks, Sampler trade-offs and UE lighting integration. Floor flickering remains unresolved; later scoped acceptances and stop decisions remain unchanged.


<a id="overview"></a>

## **Overview**

This section covers the complete asset production workflow used throughout the project, including modeling, UV preparation, texturing, material development, optimization, and asset integration.

The workflow was built around a simple principle:

**Use the right software for the right task.**

* **Blender** → Modeling, UVs, asset cleanup
* **Substance Painter** → Texturing and material creation
* **Unreal Engine 5** → Material integration, lighting, and final scene assembly

---

<a id="asset-validation--reconstruction"></a>

## **Asset Validation & Reconstruction**

<a id="challenge"></a>

### **Challenge**

Many downloaded assets appeared visually usable but contained significant production issues.

Common problems included:

* Broken geometry
* Missing textures
* Invalid pivots
* Poor UV layouts
* Excessive polygon counts
* Unstable imported materials

<a id="solution"></a>

### **Solution**

Instead of relying entirely on downloaded content, critical assets were rebuilt or repaired manually inside Blender.

This process included:

* Asset cleanup
* Geometry correction
* UV reconstruction
* Material reassignment
* Optimization

<a id="result"></a>

### **Result**

Project assets became easier to maintain, modify, and optimize.


<a href="https://github.com/user-attachments/assets/faba5acc-3b49-4279-bf26-27cb3c909ffc"><img width="960" alt="屏幕截图 2026-05-22 172227" src="../../assets/previews/site/7a3e684af6eec152.webp" /></a>

---

<a id="blender-modeling-workflow"></a>

## **Blender Modeling Workflow**

<a id="challenge-1"></a>

### **Challenge**

Several key environment assets could not be used directly and required reconstruction.

Examples included:

* Windows
* Washing Machine
* Small Props
* Interior Decorations

<a id="workflow"></a>

### **Workflow**

Blender was used primarily for:

* Modeling
* Topology Cleanup
* UV Preparation
* Polygon Reduction
* Basic Animation Setup

<a id="key-lesson"></a>

### **Key Lesson**

**Proper geometry preparation is critical.**

Even small modeling mistakes can create major problems later during texturing and material development.

<a id="result-1"></a>

### **Result**

Clean geometry significantly improved downstream workflows.

<a href="https://github.com/user-attachments/assets/ad647c60-a1e9-44b1-9e9b-876c126f617b"><img width="960" alt="屏幕截图 2026-06-01 142555" src="../../assets/previews/site/5d6c84cf7ef5c693.webp" /></a>

---

<a id="uv-preparation"></a>

## **UV Preparation**

<a id="challenge-2"></a>

### **Challenge**

Many texturing problems were ultimately caused by poor UV layouts.

Common issues included:

* Stretched textures
* Inconsistent texel density
* Oversized UV islands
* Misaligned projections

<a id="solution-1"></a>

### **Solution**

UVs were manually adjusted before entering Substance Painter.

Important considerations:

* Consistent scale
* Proper island placement
* Efficient texture usage
* Avoiding unnecessary stretching

<a id="result-2"></a>

### **Result**

Materials became easier to control and projection workflows became significantly more reliable.

<a id="key-takeaway"></a>

### **Key Takeaway**

**A good texture starts with a good UV layout.**

<a href="https://github.com/user-attachments/assets/bc03238a-6f92-4205-91d9-b25b34d8adb8"><img width="925" alt="屏幕截图 2026-05-15 165902" src="../../assets/previews/site/765979d1301f4c53.webp" /></a>


---

<a id="rapid-asset-production-workflow"></a>

## **Rapid Asset Production Workflow**

<a id="goal"></a>

### **Goal**

Create small environmental assets quickly without sacrificing visual quality.

<a id="workflow-1"></a>

### **Workflow**

1. Generate reference textures using AI tools.
2. Reconstruct simplified geometry inside Blender.
3. Prepare UVs.
4. Import into Substance Painter.
5. Use Projection workflow to transfer details.
6. Export and integrate into Unreal Engine.

<a id="advantages"></a>

### **Advantages**

* Fast production speed
* Good visual quality
* Low asset complexity
* Efficient for small props

<a id="example-assets"></a>

### **Example Assets**

* Washing Machine
* Cables
* Small Environment Props

<a id="result-3"></a>

### **Result**

A reusable workflow for rapidly producing supporting environment assets.


<a href="https://github.com/user-attachments/assets/b92a87f9-fd31-42ed-9615-59e18103ce39"><img width="960" alt="屏幕截图 2026-05-21 105336" src="../../assets/previews/site/e2fbc9b3812c959f.webp" /></a>

---

<a id="substance-painter-workflow"></a>

## **Substance Painter Workflow**

<a id="challenge-3"></a>

### **Challenge**

Materials created directly inside Blender often produced inconsistent results after importing into Unreal Engine.

<a id="solution-2"></a>

### **Solution**

Substance Painter became the primary texturing tool.

Responsibilities:

* Texture Creation
* Material Detailing
* Projection Workflow
* Surface Variation
* Export Preparation

<a id="benefits"></a>

### **Benefits**

Compared with Blender materials:

* Better texture control
* More predictable UE integration
* Cleaner export workflow
* Improved visual consistency

<a id="result-4"></a>

### **Result**

Substance Painter became the central material production tool within the pipeline.

<a href="https://github.com/user-attachments/assets/71eee27f-323f-44ca-b782-924f0103c3e4"><img width="960" alt="屏幕截图 2026-05-21 140327" src="../../assets/previews/site/28d0df3ec1a3f549.webp" /></a>
---

<a id="glass-material-development"></a>

## **Glass Material Development**

<a id="challenge-4"></a>

### **Challenge**

Glass was one of the most difficult materials in the project.

Problems included:

* Weak reflections
* Missing rain detail
* Poor visibility indoors
* Unreal Engine glass rendering limitations

<a id="solution-3"></a>

### **Solution**

Custom glass materials were rebuilt and adjusted using:

* Roughness variation
* Normal blending
* Rain masks
* Dirt masks

Additional interior lighting was introduced to improve readability.

<a id="result-5"></a>

### **Result**

The final material balanced realism and visual clarity.

<a id="technical-highlights"></a>

### **Technical Highlights**

* Rain Streak Shader
* Roughness-Driven Detail
* Reflection Tuning
* Interior Readability Optimization

<a href="https://github.com/user-attachments/assets/f21df2e0-ae03-4afa-ad63-f6642ff3a20c"><img width="960" alt="屏幕截图 2026-05-18 132950" src="../../assets/previews/site/07ea1929885f4a74.webp" /></a>
<a href="https://github.com/user-attachments/assets/d30734fe-99f8-4023-8671-79073e462ff6"><img width="960" alt="屏幕截图 2026-05-17 153348" src="../../assets/previews/site/58dd4b0d70336029.webp" /></a>

---

<a id="software-responsibility-separation"></a>

## **Software Responsibility Separation**

<a id="blender"></a>

### **Blender**

Used for:

* Modeling
* UVs
* Topology Cleanup
* Basic Animation

<a id="substance-painter"></a>

### **Substance Painter**

Used for:

* Texturing
* Material Creation
* Projection Workflow

<a id="unreal-engine-5"></a>

### **Unreal Engine 5**

Used for:

* Material Integration
* Lighting
* Blueprint Systems
* Sequencer
* Final Environment Assembly

<a id="key-takeaway-1"></a>

### **Key Takeaway**

**Trying to perform every task inside one software often creates unnecessary complexity.**

A dedicated pipeline produces better results and faster iteration.


---

<a id="technical-takeaways"></a>

## **Technical Takeaways**

Throughout production, several important lessons emerged:

* Downloaded assets are rarely production-ready.
* UV quality directly affects material quality.
* Substance Painter provides more reliable material workflows than Blender for UE projects.
* Small asset production benefits greatly from structured workflows.
* Glass materials require additional artistic adjustments to remain readable.
* A clear software pipeline dramatically improves efficiency and stability.

---

<a id="2026-12-12新增道具-uv-与天花板强光混色补记"></a>

## 2026-12-12: addendum on new-prop UVs and ceiling Hard Light blending

There have recently been two distinct goals: preserving the old UVs required by existing SP textures, and creating separate paintable UVs/Texture Sets for three new props. Restoration of the old Boolean UVs on the desks and chairs did not pass this round’s native installation run and has been paused. The new-prop approach allows supplementary unwrapping, but the latest version still awaits local and SP revalidation; see the [new-prop UV record](records/houdini/2026-12-10-new-props-uv/README.md). Reordering the old material sets must not be presented as a completed repair.

The ceiling cloud-color goal is to approach the PS Hard Light effect. Discussions covered `Blend_HardLight → Lerp → Base Color`, masks, strength, stable UVs, and color-processing differences. **This is only a proposed approach; there has been no actual UE/Painter material implementation or rendering acceptance in this round**; see the [complete Hard Light blending record](records/unreal/2026-12-11-ceiling-hardlight/README.md).
