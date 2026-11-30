"""太和 CLI：self 自检 / demo 演示。纯标准库，零依赖。

用法：
    python taihe_cli.py self
    python taihe_cli.py demo
"""

import argparse
import sys

from taihe import TaiheError, TaiheMerge


def _self() -> int:
    checks = []

    def check(name, cond):
        checks.append((name, bool(cond)))

    # 1) 多源并育：无冲突直合
    m = TaiheMerge()
    m.add_source("东源", {"甲": 1, "丙": 3})
    m.add_source("西源", {"乙": 2})
    check("无冲突直合", m.merge() == {"甲": 1, "丙": 3, "乙": 2})
    # 2) 冲突现形
    m.add_source("南源", {"甲": 9})
    conflict = m.conflicts()
    check("冲突现形（同键异值不静默）", list(conflict) == ["甲"] and conflict["甲"]["南源"] == 9)
    # 3) 无调和子拒绝合并
    try:
        m.merge()
        silent = False
    except TaiheError:
        silent = True
    check("无调和子拒绝合并", silent)
    # 4) 显式调和
    out = m.merge(lambda key, by_source: max(by_source.values()))
    check("显式调和（取异值之冲和）", out["甲"] == 9)
    # 5) 保合溯源
    check("保合溯源（甲出自两源/乙出自西源）",
          m.provenance("甲") == ["东源", "南源"] and m.provenance("乙") == ["西源"])
    # 6) 保合无失复核
    ok, detail = m.verify(out)
    check("保合无失复核", ok and "3 键合流" in detail)

    width = max(len(n) for n, _ in checks)
    all_pass = True
    for name, passed in checks:
        all_pass = all_pass and passed
        print(f"  [{'PASS' if passed else 'FAIL'}] {name.ljust(width)}")
    print("自检: 全绿" if all_pass else "自检: 存在失败")
    return 0 if all_pass else 1


def _demo() -> int:
    print("== 多源并育 ==")
    m = TaiheMerge()
    m.add_source("天官", {"节气": "冬至", "历": "太初"})
    m.add_source("地官", {"物候": "麋角解", "历": "殷正"})
    print(f"  无冲突键：节气/物候 各归其源，历 为同值不冲突")

    print("\n== 冲突现形 ==")
    m.add_source("人官", {"历": "夏正", "社": "社稷"})
    for key, by_source in m.conflicts().items():
        print(f"  键 {key} 异值：{by_source}")

    print("\n== 显式调和 ==")
    out = m.merge(lambda key, by_source: by_source["人官"])
    print(f"  调和结果：{out}")

    print("\n== 保合溯源与复核 ==")
    print(f"  历 出自：{m.provenance('历')}")
    ok, detail = m.verify(out)
    print(f"  校验：{detail}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="太和 · 保合太和（多源调和合并）")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("self", help="自检断言")
    sub.add_parser("demo", help="演示：并育→冲突现形→调和→溯源复核")
    args = parser.parse_args()
    if args.cmd == "self":
        return _self()
    return _demo()


if __name__ == "__main__":
    sys.exit(main())
