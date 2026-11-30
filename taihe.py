"""太和 · 保合太和（taihe）

道统出处：保合太和，乃利贞——冲和之极，万物并育而不相害。
工程映射：多源调和合并（deterministic merge）——
  1) 并育不相害：多源登记，键不冲突则自然合流；
  2) 冲突现形：多源同键异值，不许静默吞并，须显式调和；
  3) 保合溯源：合并结果逐键可查出自何源；
  4) 保合无失：合并后复核，键无丢失、值与源一致。

纯标准库，零依赖。
"""

from __future__ import annotations

from typing import Callable, Mapping

__version__ = "0.1.0"


class TaiheError(ValueError):
    """太和算子入参或不变量违规。"""


class TaiheMerge:
    """多源调和账：登记、冲突现形、显式调和、溯源复核。"""

    def __init__(self) -> None:
        self._sources: dict[str, Mapping] = {}

    # ---- 登（多源并育）
    def add_source(self, source_id: str, mapping: Mapping) -> None:
        if not source_id:
            raise TaiheError("源标识不可为空")
        if not isinstance(mapping, Mapping):
            raise TaiheError(f"源 {source_id} 须为键值映射")
        if source_id in self._sources:
            raise TaiheError(f"源 {source_id} 已登，重登拒绝（只增不覆盖）")
        self._sources[source_id] = dict(mapping)

    # ---- 现形（冲突不静默）
    def conflicts(self) -> dict[str, dict[str, object]]:
        """多源同键异值：{键: {源: 值}}，键序确定。"""
        keys: set = set()
        for mapping in self._sources.values():
            keys |= set(mapping)
        out: dict[str, dict[str, object]] = {}
        for key in sorted(keys, key=str):
            by_source = {
                sid: m[key] for sid, m in self._sources.items() if key in m
            }
            values = {repr(v) for v in by_source.values()}
            if len(values) > 1:
                out[str(key)] = by_source
        return out

    # ---- 调（显式调和）
    def merge(self, resolver: Callable[[str, dict], object] | None = None) -> dict:
        """无冲突直合；有冲突须给调和子，拒绝静默吞并。"""
        conflicts = self.conflicts()
        if conflicts and resolver is None:
            raise TaiheError(
                f"冲突现形：{len(conflicts)} 键多源异值，须显式调和方可合"
            )
        merged: dict = {}
        for sid in sorted(self._sources):
            for key, value in self._sources[sid].items():
                if str(key) in conflicts:
                    merged[key] = resolver(str(key), dict(conflicts[str(key)]))
                else:
                    merged[key] = value
        return merged

    # ---- 溯源（保合溯源）
    def provenance(self, key) -> list[str]:
        """键出自何源，源序按登记字典序。"""
        return sorted(sid for sid, m in self._sources.items() if key in m)

    # ---- 复核（保合无失）
    def verify(self, merged: Mapping) -> tuple[bool, str]:
        """合并结果复核：无冲突键值与唯一源一致，键无丢失。"""
        all_keys: set = set()
        for mapping in self._sources.values():
            all_keys |= set(mapping)
        conflicts = self.conflicts()
        missing = [str(key) for key in all_keys if key not in merged]
        if missing:
            return False, f"保合有失：{len(missing)} 键丢失"
        for key in all_keys:
            if str(key) in conflicts:
                continue
            owners = self.provenance(key)
            if not owners or merged[key] != self._sources[owners[0]][key]:
                return False, f"保合有失：键 {key} 与源不一致"
        return True, f"保合无失：{len(merged)} 键合流，冲突 {len(conflicts)} 处"
