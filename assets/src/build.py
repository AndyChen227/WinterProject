#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一键重画全部插图：python3 assets/src/build.py

每个 fig_*.py 负责一组图，画好后直接写到它在仓库里的位置。
想改哪张图，就改对应的 fig_*.py，再运行这个脚本。
"""
import importlib
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, HERE)

GROUPS = ["fig_stickers", "fig_deco", "fig_home", "fig_plan", "fig_docs", "fig_bom", "fig_journal", "fig_study"]

if __name__ == "__main__":
    only = sys.argv[1:]
    total = 0
    for name in GROUPS:
        if only and name not in only and name.replace("fig_", "") not in only:
            continue
        try:
            mod = importlib.import_module(name)
        except ModuleNotFoundError:
            continue
        files = mod.build(ROOT)
        total += len(files)
        print(f"{name:13s} {len(files):2d} 张")
        for f in files:
            print("   ", os.path.relpath(f, ROOT))
    print(f"共 {total} 张")
