<!-- language-switch:start -->
<p align="right">
  <a href="../../Packaging.md"><kbd>中文</kbd></a> ·
  <a href="Packaging.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/Packaging.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="packaging--delivery-pipeline"></a>

# Packaging & Delivery Pipeline

<a id="goal"></a>

## Goal

Prepare the project for public release and ensure external users can successfully download, extract, launch, and complete the experience.

<img width="2558" height="1595" alt="image" src="https://github.com/user-attachments/assets/2089cb77-5cbf-4c9e-bb65-1ea8bf2151f5" />


---

<a id="asset-cleanup"></a>

## Asset Cleanup

<a id="challenge"></a>

### Challenge

Several downloaded assets introduced packaging instability:

* Broken references
* Missing materials
* Unused dependencies
* Invalid mesh settings

<a id="solution"></a>

### Solution

To stabilize the project:

* Removed unused assets
* Replaced problematic downloaded content
* Rebuilt critical scene assets
* Reduced dependency complexity

<a id="result"></a>

### Result

* Cleaner project structure
* Fewer packaging warnings
* Improved project stability

<img width="3766" height="1297" alt="屏幕截图 2026-06-01 130634" src="https://github.com/user-attachments/assets/f4732c2a-cc58-4e9f-a400-b12ee22a1264" />


---

<a id="collision--environment-validation"></a>

## Collision & Environment Validation

<a id="challenge-1"></a>

### Challenge

Certain imported objects contained unexpected collision settings.

Players could become blocked by decorative objects that were never intended to affect gameplay.

<a id="solution-1"></a>

### Solution

* Reviewed imported assets
* Disabled unnecessary collision
* Validated scene navigation
* Used Collision View debugging

<a id="result-1"></a>

### Result

* Stable navigation flow
* No unintended gameplay blocking
* Cleaner environment setup

<img width="3046" height="2005" alt="屏幕截图 2026-05-03 203755" src="https://github.com/user-attachments/assets/3a3f706d-665a-4fe3-ad83-a94f46744b90" />
<img width="2998" height="1765" alt="屏幕截图 2026-05-03 204146" src="https://github.com/user-attachments/assets/0eaaa092-7eb1-455c-a51b-0d24f555692a" />

---

<a id="naming-convention-standardization"></a>

## Naming Convention Standardization

<a id="challenge-2"></a>

### Challenge

Some assets and folders used inconsistent naming conventions.

Non-English names and unclear folder structures increased packaging risk.

<a id="solution-2"></a>

### Solution

* Standardized asset names
* Reorganized folder structure
* Switched to English naming convention

<a id="result-2"></a>

### Result

* Cleaner project organization
* Easier debugging
* Reduced packaging issues

---

<a id="map-packaging-configuration"></a>

## Map Packaging Configuration

<a id="project-structure"></a>

### Project Structure

* Main Menu Level
* Gameplay Level

The menu level acts as the project entry point.

Gameplay content is loaded separately after player interaction.

<a id="configuration"></a>

### Configuration

* Configured Startup Map
* Added required maps to packaging settings
* Verified level transitions

<a id="result-3"></a>

### Result

The final build launches into the menu and transitions correctly into gameplay.

<img width="1356" height="283" alt="屏幕截图 2026-05-23 152107" src="https://github.com/user-attachments/assets/fe0c23ce-4759-480f-8d1c-f678be49b9e6" />
<img width="1525" height="774" alt="屏幕截图 2026-05-23 153230" src="https://github.com/user-attachments/assets/705d7655-9c52-41a2-a125-1c434549ab20" />


---

<a id="visual-studio-toolchain-debugging"></a>

## Visual Studio Toolchain Debugging

<a id="challenge-3"></a>

### Challenge

Packaging repeatedly failed despite the project being Blueprint-based.

Build logs reported Visual Studio compiler compatibility warnings.

Initially, the issue appeared to be related to Unreal Engine services or editor configuration.

<a id="investigation"></a>

### Investigation

Multiple debugging attempts included:

* UE editor configuration changes
* Visual Studio reinstallation
* Compiler version testing
* Build log analysis

After reviewing packaging logs, the real issue was identified as an MSVC toolchain compatibility problem.

<a id="solution-3"></a>

### Solution

Installed:

**MSVC v143 - VS2022 C++ x64/x86 Build Tools (v14.38)**

through Visual Studio Installer.

<a id="result-4"></a>

### Result

Packaging completed successfully.

---

<a id="technical-highlight"></a>

## Technical Highlight

**Even a Blueprint-based UE project can trigger C++ toolchain requirements during packaging.**

Understanding the build environment is essential for successful Unreal Engine deployment.

<img width="3753" height="876" alt="屏幕截图 2026-05-22 235754" src="https://github.com/user-attachments/assets/a50f7716-e452-42c7-869b-03995991748c" />
<img width="3794" height="885" alt="屏幕截图 2026-05-22 235807" src="https://github.com/user-attachments/assets/558b97c5-97c7-41d7-bd54-fa7014253099" />


---

<a id="package-size-optimization"></a>

## Package Size Optimization

<a id="challenge-4"></a>

### Challenge

Initial build size exceeded upload limits.

<a id="optimization-steps"></a>

### Optimization Steps

* Removed unused assets
* Deleted unnecessary textures
* Reduced texture resolution to 1024
* Cleaned project directories
* Compressed using 7-Zip

<a id="result-5"></a>

### Result

**Final compressed package: ~845 MB**

Successfully uploaded.

<img width="845" height="997" alt="屏幕截图 2026-06-01 131051" src="https://github.com/user-attachments/assets/ff827f99-e5d6-4dab-a3a4-be46b2a146ca" />
<img width="822" height="1083" alt="屏幕截图 2026-06-01 131017" src="https://github.com/user-attachments/assets/2e144db4-35c8-4100-88b5-2c4b8f778344" />


---

<a id="external-validation-test"></a>

## External Validation Test

<a id="test-procedure"></a>

### Test Procedure

* Download package
* Extract archive
* Launch game
* Test menu
* Test video playback
* Test audio
* Test gameplay flow
* Test ending sequence

<a id="result-6"></a>

### Result

All systems functioned correctly from a player perspective.

No:

* Missing videos
* Missing audio
* Launch failures
* Packaging errors

<img width="528" height="332" alt="屏幕截图 2026-06-01 131428" src="https://github.com/user-attachments/assets/dcc05f15-fcc0-4493-9702-f64a3b3f58c9" />




---

<a id="key-takeaway"></a>

## Key Takeaway

Packaging is not a single export button.

Successful delivery requires:

* Asset management
* Collision validation
* Naming conventions
* Level configuration
* Toolchain compatibility
* Size optimization
* External testing

This process provided practical experience with the complete Unreal Engine delivery pipeline from project development to public release.




<a id="2026-12-12-中文补充scenecue-插件分享包"></a>

## 2026-12-12 Supplement: The SceneCue Plugin Sharing Package

[Read the plugin identification, candidate package, and sharing notes](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md). This plugin-sharing work has a separate acceptance scope from the Windows game packaging above: the candidate retains source and existing editor DLLs, removes build caches/debug symbols, and underwent archive and file-integrity checks. It was not rebuilt or installed on another machine. The author chose to upload it to Google Drive manually; no public download link has been confirmed.

<a id="2026-12-12-技术补记凉亭-hda-是另一种交付"></a>

## Technical Supplement, 2026-12-12: The Pavilion HDA Is a Separate Deliverable

[Pavilion HDA packaging](records/houdini/2026-12-11-pavilion-hda/README.md) currently has source scripts and offline checks, but no successful native asset export, fresh-instance test, or UE Cook/Bake record. Bake uses Houdini Engine’s built-in functionality; a ZIP containing packager source is not an exported HDA.

The historical Windows game release above, the same-day SceneCue candidate package, and its community presentation are all accepted separately from this HDA. The current GitHub supplement publishes documentation only, without script source, plugin binaries, or model files.

