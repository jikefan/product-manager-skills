# Contributing

欢迎改进需求澄清、PRD 评审和 PR 审查。优先提交能复现具体沟通或质量门禁问题的小改动，不为单个案例增加所有项目都要遵守的规则。

## 保持边界

- 面向不熟悉技术的产品解释原因、影响和可选择的业务结果。
- 保留用户明确决定，将建议、假设和未知分别标注。
- 用当前可取得的背景查证事实；没有代码或文档时不编造。
- 不把某家公司的目录、对象名称、业务规则或用户数据写进通用 skill。
- 不新增未授权的代码实现、发布、自动发送消息、hooks或遥测。
- 不复制无法按MIT分发的第三方文本。引用外部方法时注明来源，实际复用文本时保留其要求的许可说明。

## 提交前检查

```bash
python -m pip install -r requirements-dev.txt
python scripts/sync_manifests.py --check
python scripts/validate.py
python -m unittest discover -s tests -v
```

修改版本或共享元数据时，先改根 `plugin.json`，再运行 `python scripts/sync_manifests.py`。四份兼容文件由脚本生成，CI检查它们是否漂移。

有Claude Code时可额外运行：

```bash
claude plugin validate . --strict
claude plugin validate .claude-plugin/plugin.json --strict
```

当前Claude CLI的上述命令校验插件和marketplace；各skill的正文、元数据及引用由仓库的Python校验器检查。

修改会影响对话行为时，用[人工回归场景](evals/scenarios.md)核对。报告使用了什么模型和输入、实际输出及限制；不要只写“测试通过”。复杂改动可用未看到预期答案的独立评审，注意训练样例与盲测的区别。

PR说明写清问题、改动和验证。公开issue与PR只使用匿名或虚构样例，不贴客户数据、内部仓库、真实凭据或私有PRD全文。
