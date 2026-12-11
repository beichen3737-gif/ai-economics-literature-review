# 分期政策评估的事前趋势诊断
从 [研究问题](问题.md) 开始。工作台采用逐文件调用。在每轮读取 [搜索](skills/search/SKILL.md)、[精读](skills/read/SKILL.md)、[归档](skills/archive/SKILL.md)，最后读取 [研究边际 Agent](agents/research.md)。第一轮冻结后，再将首轮反证条件交给同一套工具。

## 阅读入口

|轮次|检索输入与候选|交给精读的材料|输出判断|
|---|---|---|---|
|首轮|[问题与标准](问题.md)、[首轮检索](rounds/1-search.md)|[原文定位卡](materials/首轮原文摘记.md)|[首轮备忘录](rounds/1-memo.md)|
|补检|首轮备忘录末尾的反证条件、[补检记录](rounds/2-search.md)|[补检定位卡](materials/补检原文摘记.md)|[第二轮备忘录](rounds/2-memo.md)|

四篇论文集中在 [文献库索引](vault/索引.md)。将 vault/ 作为文件夹在 Obsidian 中打开即可使用双链。检索渠道为 OpenAlex，全文来自 Cambridge University Press。每个候选的 DOI 或版本标识在检索表内。

## 如何调用

在 AI 工作台打开本目录，要求它读取 README 和 问题.md，按表中次序执行三项 Skill 和研究边际 Agent，先保存首轮文件。补检时再次读取同一套定义，显式传入已保存的首轮备忘录，以可能推翻首轮判断的证据作为检索输入，写入新文件。采用项目内可见 Markdown 定义，无需安装工作台扩展。

本次工作台为 Codex。研究问题、检索、论文定位、两轮判断与校核工作记在 [实际运行记录](运行记录.md)。[原文核查答复](核查记录.md) 已填写，并标明执行者。可在本题目录用 `python scripts/archive.py --doi 10.1017/pan.2022.8` 重做 DOI 去重和反向链接检查。各次 Git 提交见 提交记录.md。
