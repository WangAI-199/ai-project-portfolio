# AI 应用与业务落地｜个人作品集

> 个人 AI 辅助开发实践项目，展示数据为模拟数据，非企业官方产品。

聚焦酒店一线业务与零售内容流程。案例展示业务规则、产品决策、AI 协作实现与验证边界。

[浏览作品集网站](https://wangai-199.github.io/ai-project-portfolio/) · [业务流程图与验证说明](docs/cases.md) · [Python 规则示例](examples/shift_validation.py)

## 智能交接班本

- **场景与能力**：待办工作台、跨班事项延续、双方确认、客诉跟踪、历史轨迹。
- **个人贡献**：梳理交班与接班职责、定义事项状态和确认规则、组织验收。AI 辅助实现与测试。
- **验证**：V1.4.0 配置的隔离演示，使用虚构数据。回归 107 项通过，并发同键提交 1 项失败。

[![隔离环境的交接待确认页](assets/images/handover/handover.png)](assets/images/handover/handover.png)

[案例详情](projects/handover.html)

## 酒店自动排班工具

- **场景与能力**：使用 OR-Tools CP-SAT 求解班表，支持岗位覆盖、指定休息、工时校验、历史版本及 Excel 导出。
- **个人贡献**：定义班次、工时公平和异常规则，设计验收场景。AI 辅助实现求解、桌面界面和测试。
- **验证**：Windows V1.0.1，独立数据目录自检通过；备份恢复在显式工作目录下复验通过。展示为本地测试。

[![使用虚构员工生成的班表](assets/images/scheduling/result.png)](assets/images/scheduling/result.png)

[案例详情](projects/scheduling.html)

## AI 在地礼宾

- **场景与能力**：门店档案、推荐生成、人工审核、版本发布、客人端搜索与筛选。
- **个人贡献**：定义推荐场景、审核门槛和客人端体验。AI 辅助实现任务队列和审核界面。
- **验证**：云端测试与模拟门店验证；本地 V1.0 实拍确认测试模式工作台可打开。尚无线下门店投入使用。

[![在地礼宾测试模式工作台的脱敏局部](assets/images/concierge/workbench.png)](assets/images/concierge/workbench.png)

[案例详情](projects/concierge.html)

## 零售内容自动化

- **场景与能力**：n8n 手动触发、整理图文素材、内容合并、压缩与文件输出。
- **个人贡献**：拆解内容处理步骤、定义人工检查点、核查输出。AI 辅助整理工作流和内容实现。
- **验证**：历史手动执行与图文产物可定位。意向识别、商品规则和渠道联调仍待独立验证。
- **截图**：暂无可公开实拍，[查看业务流程图](docs/cases.md#零售内容自动化)。

[案例详情](projects/retail.html)

## 本地预览与维护

直接用浏览器打开 [index.html](index.html)。新增案例时在 `projects/` 新建详情页、更新首页卡片，并将脱敏图片放入 `assets/images/` 对应目录。为图片填写替代文字，并保留原图入口。
