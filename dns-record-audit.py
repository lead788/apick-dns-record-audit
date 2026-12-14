#!/usr/bin/env python3
"""도메인 DNS 조회 감사 — 도메인 목록의 IP 확인 결과를 정리하고 지난 실행과 달라진 도메인을 알려 줍니다."""
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from apick_lib.engine import main  # noqa: E402


def run():
    with open(os.path.join(HERE, "recipe.json"), encoding="utf-8") as fh:
        recipe = json.load(fh)
    return main(recipe, sys.argv[1:])


if __name__ == "__main__":
    sys.exit(run())
