<!-- language-switch:start -->
<p align="right">
  <a href="../en/Houdini.md"><kbd>English</kbd></a> ·
  <a href="Houdini.md"><kbd>Deutsch ✓</kbd></a> ·
  <a href="../../Houdini.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Houdini · Prozedurale Assets und Animationspipelines

Fallstudien zu parametrischer Assetstruktur, animierten UVs, codegestützter Generierung und Cache-Ausgabe für UE-Umgebungen.

[← Portfolio](README.md) · [Ein Leben Mehr](projects/ein-leben-mehr/README.md)

## Prozedurale Klassenraum-Assets: parametrische Modellierung und Animationsausgabe

Bauteil-/Steuerpunktstruktur, HDA-Schnittstellen, Houdini-Engine-Sessions, prozedurale Bewegung und Geometry-Cache-Ausgabe.

[Zur technischen Fallstudie →](records/houdini/modeling-and-initial-motion/README.md)

## UV-Pipeline für animierte Assets: Referenzabbildung und Topologiezuordnung

UV-Attributebene, Time-Shift-Referenz, Flächeneckenzuordnung, Texeldichte und Texturkompatibilität nach Topologieänderungen.

[Zur technischen Fallstudie →](records/houdini/uv-and-material-workflow/README.md)

## Codegestützte prozedurale Assets: Regeln, Regler und Qualitätsprüfung

Python-/Node-Erzeugungsregeln, Objekt-IDs und Zufalls-Seeds, framegesteuerte Bewegung, parametrisierte Änderungen und Assetprüfung.

[Zur technischen Fallstudie →](records/houdini/code-assisted-prop-production/README.md)

## Konkrete Fragen vertiefen

| Thema | Bericht |
| --- | --- |
| Objektfolge | [Dual Stash und starre Objektfolge](records/houdini/2026-12-09-rigid-follow-stash/README.md) |
| Buchplatzierung | [Zufällige Bücherstapel auf Tischen](records/houdini/2026-12-09-desktop-books-random/README.md) |
| Papier und Regale | [Abstände, UVs und Materialien](records/houdini/2026-12-05-paper-bookcase/README.md) |
| Werkzeugpaketierung | [Pavillonregler und HDA-Exportversuche](records/houdini/2026-12-11-pavilion-hda/README.md) |

[Environment Art und Komposition](Environment.md) · [Aktuelle Problemliste](RECENT_WORK.md)

---

<a id="exterior-depth-nov29-dec03"></a>
<a id="lookdev-nov23-28"></a>
<a id="houdini-development-log"></a>
<a id="2026-12-12近期补记与当前任务边界"></a>
<a id="classroom-lights-uv-20261206"></a>
<a id="2026-12-06灯下移后-uv-拓扑失配按面角接入更新参考成功"></a>
<a id="ai-workflow-rd-20261206"></a>
<a id="2026-12-06ai-辅助资产工作流的五层研发与凉亭原生验证"></a>
<a id="corridor-uv-20261206"></a>
<a id="2026-12-06走廊墙地顶无棋盘格的-uv-debug"></a>
<a id="paper-bookcase-20261205"></a>
<a id="2026-12-05墙纸间距书柜方块拓扑与独立-uv材质"></a>
<a id="city-forest-20261129"></a>
<a id="2026-11-29chapter-2-窗外城市生成器与远景植被卡片ai-交接"></a>
<a id="1-目标和工作分工"></a>
<a id="2-工程与版本防返工"></a>
<a id="3-楼体生成几何与-uv-一起设计"></a>
<a id="4-城市排列与建筑原型生成解耦"></a>
<a id="5-城市材质与-ue-输出"></a>
<a id="6-植被透明贴图不是几何"></a>
<a id="7-植被-v2按实际宽度连续种树不做十字"></a>
<a id="8-关键-debug透明背景必须真正不遮挡最终用户确认成功"></a>
<a id="9-houdini-节点定义污染不要再破坏全局-geometry"></a>
<a id="10-后续-ai-工作协议与验收顺序"></a>
<a id="word-20261214-walls"></a>
<a id="project-overview"></a>
<a id="教室真实世界--异化世界"></a>
<a id="当前决策两套独立资产"></a>
<a id="baseline-1126-merged-20261126"></a>
<a id="2026-11-261126-桌椅与教室完整合并用户确认接近理想效果"></a>
<a id="1-唯一工作文件与两个受保护的正确源"></a>
<a id="2-本次真正做了什么"></a>
<a id="3-文件身份和实际验证结果"></a>
<a id="4-桌椅成功版本的关键实接线"></a>
<a id="5-教室成功链继续保持原样"></a>
<a id="6-仍需保留的外部资源与查看设置"></a>
<a id="7-文件已合并不等于窗口已加载本次实际发生的误会"></a>
<a id="8-后续操作约束与证据边界"></a>
<a id="room-uv-animation-20261125"></a>
<a id="2026-11-25教室本体的正确-uv-接回原动画完整导出成功"></a>
<a id="1-已经确认的结果以及证据范围"></a>
<a id="2-文件档案哪些能作为基线哪些已经废弃"></a>
<a id="3-工程实际长什么样"></a>
<a id="两级细分是原造型动画的一部分"></a>
<a id="4-先得到正确的静态展开"></a>
<a id="15-个材质集与-uv-空间"></a>
<a id="5-原始错误链与真正的覆盖点"></a>
<a id="6-最终成功接线正确-uv-直接进入原动画"></a>
<a id="正确的-uv-复制单位是面局部面角"></a>
<a id="分组与材质的保留顺序"></a>
<a id="本次实际移除的旧处理"></a>
<a id="7-本次排雷表不要重复采用的做法"></a>
<a id="44-个越界面角的实测记录"></a>
<a id="8-以后制作正确-uv带动画模型的顺序"></a>
<a id="9-导出给-spue使用原正式节点"></a>
<a id="10-为什么这次更快以及哪些原因还不能断言"></a>
<a id="11-留档本次成功的专用改接脚本"></a>
<a id="12-后续接手时的优先级"></a>
<a id="2026-11-24改变椅子数量替换书本后的-uv-修复"></a>
<a id="已保存版本与验收证据"></a>
<a id="成因旧的全场景编号不能直接用于新数量"></a>
<a id="成功方法按独立连通零件复用已有-uv"></a>
<a id="两个特殊零件完整拓扑不同但剩余面仍有对应"></a>
<a id="书本保留源-uv绕过错误的旧全场景复制"></a>
<a id="可恢复脚本要求"></a>
<a id="教室本体导出耗时11-月-24-日历史诊断已由新成功记录更新"></a>
<a id="word-20261214-desks"></a>
<a id="procedural-workflow"></a>
<a id="1-静止参考-uv--动画几何"></a>
<a id="重要边界这是按顺序复制不是稳定-id-匹配"></a>
<a id="2-统一纹理密度"></a>
<a id="3-在进入减面前携带正确-uv"></a>
<a id="node-breakdown"></a>
<a id="troubleshooting"></a>
<a id="金属外壳上段杆uv-没消失而是过小"></a>
<a id="文件与证据来源"></a>
<a id="验证状态"></a>
<a id="木头密度与朝向是两件事"></a>
<a id="defaultmaterial-与材质归属"></a>
<a id="脚本与操作经验"></a>
<a id="word-20261214-engine"></a>
<a id="unreal-engine-integration"></a>
<a id="桌椅与静态动画切换的后续验收顺序"></a>
<a id="性能现状"></a>
<a id="results--next-steps"></a>
<a id="状态总表"></a>
<a id="后续-codex-接手顺序"></a>
<a id="墙体沿用的原则"></a>

[Vollständiges Entwicklungsjournal und Node-Notizen](Houdini_SOURCE_NOTES.md)
