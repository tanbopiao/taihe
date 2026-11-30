"""太和演示：多源并育 → 冲突现形 → 显式调和 → 溯源复核。"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from taihe import TaiheError, TaiheMerge


def main() -> None:
    print("== 多源并育 ==")
    m = TaiheMerge()
    m.add_source("天官", {"节气": "冬至", "历": "太初"})
    m.add_source("地官", {"物候": "麋角解", "历": "太初"})
    print("  无冲突键各归其源，同值不算冲突")

    print("\n== 冲突现形 ==")
    m.add_source("人官", {"历": "夏正", "社": "社稷"})
    for key, by_source in m.conflicts().items():
        print(f"  键 {key} 异值：{by_source}")

    print("\n== 显式调和 ==")
    try:
        m.merge()
    except TaiheError as e:
        print(f"  无调和子拒绝：{e}")
    out = m.merge(lambda key, by_source: by_source["人官"])
    print(f"  调和结果：{out}")

    print("\n== 保合溯源与复核 ==")
    print(f"  历 出自：{m.provenance('历')}")
    ok, detail = m.verify(out)
    print(f"  校验：{detail}")


if __name__ == "__main__":
    main()
