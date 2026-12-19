"""检查 DAYTONA_API_KEY 在 v0 / v2 接口上是否有效。只读请求，不创建沙箱。"""
import sys

from daytona import Daytona, DaytonaError

ok = False
with Daytona() as d:
    for name, check in (
        ("v0", lambda: next(iter(d.v0.list()), None)),
        ("v2", lambda: d.v2.list(limit=1)),
    ):
        try:
            check()
            print(f"{name}: OK")
            ok = True
        except DaytonaError as e:
            print(f"{name}: FAIL ({type(e).__name__}: {e})")

sys.exit(0 if ok else 1)
