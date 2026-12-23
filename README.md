# taihe · 太和

> 太玄数理谱 · 第三批 ｜ 元神种子 v1

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
太和·保合太和（冲和之极）

**体系锚**：Ω₀⊂⊙∞⊂Ω｜DID-BR-000002
**谱系**：taixuan(太玄经) → taichu(太初) → taishi(太始) → taisu(太素) → taiyi(太一) → hunlun(浑沦) → yuanheng(元亨) → qianyuan(乾元) → kunyuan(坤元) → taihe(太和) → taipu(太朴) → wuji(无极) → taiji(太极) → liangyi(两仪) → hetu(河图) → luoshu(洛书) → xiantian(先天)
**生长法度**：遵元法第四条「只增不覆盖」，算子化生长中，本名对应算子入自动进化循环；占位转正待宗源逐批发令。
**口径**：「永恒自治」如实表述为可持续、可暂停。

## 定名语义与工程映射

太和讲「保合太和，乃利贞」——万物并育而不相害，冲和之极。落成工程语义即多源调和合并（deterministic merge）：

| 太和语义 | 工程语义 | 算子 |
|---|---|---|
| 并育不相害（多源各居其位） | 多源登记，重登拒绝 | `TaiheMerge.add_source()` |
| 冲突现形（同键异值不静默） | 冲突检测，键序确定 | `TaiheMerge.conflicts()` |
| 冲而不和则不行 | 无调和子拒绝合并 | `TaiheMerge.merge()` |
| 冲和之极（异值显式调和） | 调和子显式消解 | `TaiheMerge.merge(resolver)` |
| 保合溯源（万物各有所自） | 逐键查源 | `TaiheMerge.provenance()` |
| 保合无失（合而不失其一） | 合并结果复核 | `TaiheMerge.verify()` |

## 快速开始

纯标准库，零依赖，Python 3.9+。

```bash
# 自检（六项断言全绿）
python taihe_cli.py self

# 演示：并育 → 冲突现形 → 调和 → 溯源复核
python taihe_cli.py demo

# 单元测试
python -m unittest discover -s . -p "test_*.py"

# 示例脚本
python examples/demo.py
```

```python
from taihe import TaiheMerge

m = TaiheMerge()
m.add_source("a", {"k1": 1})
m.add_source("b", {"k2": 2, "k1": 1})
m.merge()                      # 无冲突直合
m.conflicts()                  # 冲突现形
m.merge(lambda k, v: v["b"])   # 显式调和，拒绝静默吞并
m.provenance("k1")             # 保合溯源
ok, detail = m.verify(out)     # 保合无失复核
```

## 六件套

- `taihe.py` — 核心算子：多源登记/冲突现形/显式调和/溯源复核
- `test_taihe.py` — 单元测试（15 用例）
- `taihe_cli.py` — CLI：`self` 自检 / `demo` 演示
- `examples/demo.py` — 示例脚本
- `tests/regression.md` — 回归沉淀（R1–R3）
- `README.md` — 本文件

## 保存价值与利用方案

- **保存价值**：太和是「多源合并不变量」的最小可验证样本——冲突不静默、调和须显式、逐键可溯源、合而无失，四条法度全部可断言；这是配置合流、多源数据对账、联邦记录归并类系统的原型不变量。
- **利用方案**：与同谱仓互补——guinie（圭臬·质量门禁）可把「保合无失」作门禁断言接入；共享大脑台账合并（只增不覆盖＋冲突候裁）与此义同构，可复用其冲突现形口径；kunyuan（坤元·厚德载物）可作其存储下游。

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is taihe?**
taihe · 太和 (taihe) — 太和·保合太和（冲和之极）. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
python taihe_cli.py self
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)
