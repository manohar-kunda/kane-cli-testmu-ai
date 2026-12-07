import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="1456be3f-288e-4506-be21-56090ce971c2",
    name="Install Kane CLI Tool",
    tc_id="TC-8",
    network=os.getenv("NETWORK", "false").lower() == "true",
    auto_heal_version="AH2",
    default_action_timeout_ms=60000,
    default_navigation_timeout_ms=60000,
    kane_run_v4=True,
)

@testmu.test
async def test(page: Page):
    pass


if __name__ == "__main__":
    testmu.run(test)