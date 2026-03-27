# Round 3 Review — IDEA-10 BoundaryBench

**Overall Score**: 8.2/10
**Verdict**: REVISE
**Thread ID**: 019d0095-73ae-77f2-a080-f7f2122a7007
**Status**: MAX_ROUNDS (3) 已达到，使用此版本作为最终提案

## Score Table

| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 9/10 |
| Method Specificity | 8/10 |
| Contribution Quality | 8/10 |
| Frontier Leverage | 8/10 |
| Feasibility | 8/10 |
| Validation Focus | 8/10 |
| Venue Readiness | 8/10 |
| **Overall** | **8.2/10** |

## Anchor Status: Preserved ✓

## Contribution: Sharp ✓

论文现在清晰定义为"基于编辑器原生信号的预编辑涟漪边界预测基准"。

## Method Tightness: 基本精简

剩余冗余：校准器中的 `relation type` 特征在关系不相交划分下无法迁移到未见测试关系；事后知情基线定义不精确。

## Remaining Critiques (Minor)

1. **校准器特征修复**：`relation type` 在关系不相交划分下，测试集含有训练集未见的关系类型 → 替换为更粗粒度的关系族特征（如 Wikidata 关系本体的高层类别）或直接删除
2. **a* 精确定义**：`∇_θ log p(a*|q)` 中的 a* 需要在实体/别名层级明确定义；标签和梯度目标使用同一候选集聚合规则
3. **事后知情基线精简**：一句话定义或直接删除；作为上界参考不应出现在主要声明中
4. **Taylor 线性化定位**：保持为操作性代理，不作为论文核心新颖性；核心新颖性是基准和部署框架

## Simplification Opportunities

1. 从主校准器删除 `relation type` 或替换为粗粒度关系族特征
2. 若事后知情基线只作为天花板，从主声明删除
3. 局部性相关性分析和分层分析放入附录（不改变主结论）

## Modernization Opportunities

1. 用 JVP/VJP 原语计算 `⟨Δθ_e, ∇θ log p(a*|q)⟩`（避免全梯度实体化）
2. 标签和梯度目标使用同一别名聚合规则
3. SERAC 的路由不确定性作为弃权信号直接使用

<details>
<summary>完整原始评审响应</summary>

This version preserves the anchor and is close to a clean ICML benchmark pitch. The main improvement is real: the object being measured is now editor-native pre-edit signal, and the theory is tied to a deployment decision rather than just metric non-correlation.

No dimension below 7. Overall 8.2/10, Verdict: REVISE.

Problem Anchor: Preserved. Dominant Contribution: Sharp. Method: Mostly tight.

Remaining issues: (1) relation type in calibrator under relation-disjoint split doesn't transfer to unseen test relations; (2) a* definition needs entity-level alias handling; (3) post-hoc informed baseline underdefined; (4) Taylor linearization should stay secondary.

</details>
