::: {.zx-project-detail}
### 如何判断升级风险？

Python 3.13 中，`root.glob("**")` 也会匹配普通文件。在循环里，[检查根目录](https://zhenguoxu.github.io/versionlens-kg/#cases/wrong_guard)并不能保证每个匹配项都是目录。[检查匹配项本身](https://zhenguoxu.github.io/versionlens-kg/#cases/same_guard)可以避免对匹配到的普通文件调用 `iterdir()`。[查看官方版本证据](https://zhenguoxu.github.io/versionlens-kg/#evidence)

### 评测结果

在 40 个受控开发案例中，P0 对 10 个案例提示风险，对 6 个案例排除该项影响，对其余 24 个案例保留判断。所有结果都与预设标签一致，确定性覆盖率为 40%（16/40）。这组数据只用于检验现有规则。[查看评测与基线对比](https://zhenguoxu.github.io/versionlens-kg/#benchmarks)
:::

<!--
填写时移除注释标记，并以真实内容替换以下说明。保留注释会显示空状态。

## 项目名称

一句话说明具体问题、应用范围与当前状态。

- 我的工作
- 方法与实现
- 验证与局限

按需附上真实仓库、演示或相关文章的 Markdown 链接。复制此段可增加项目。
-->
