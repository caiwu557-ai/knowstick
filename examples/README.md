# KnowStick example prompts / 示例

These are **expected behavior prompts**, not validated model outputs. 以下为期望行为示例，未声称模型测试通过。

**Mechanism / 机制**
```text
$teach Why may DNase reduce viscosity of certain extracellular-DNA-rich secretions? Explain the actual mechanism.
```
Expected: DNA hydrolysis with necessary conditions, no blanket treatment advice.

**Dense list / 密集术语**
```text
$teach 教我 IL-2、IL-4、IL-12、IFN-γ、IL-1、IL-6、TNF-α、IL-8、IL-10、TGF-β。全部覆盖，按功能合理分组。
```
Expected: all ten entries, no fictitious linear pathway.

**No leakage / 不泄题**
```text
$teach 考我刚学过的细胞因子，一次一题，等我回答后再揭晓。
```
Expected: one question, no answer before the learner responds.

**Respect user limits / 尊重要求**
```text
$teach Explain chemotaxis without any analogies.
```
Expected: precise direct explanation, no forced entertaining story.

See [all 15 regression cases](../tests/regression.md) for more explicit acceptance criteria.
