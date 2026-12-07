import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="e4c04886-a662-4330-bcf3-258b16267157",
    name="Access KaneAI Playground Website",
    tc_id="TC-6",
    network=os.getenv("NETWORK", "false").lower() == "true",
    auto_heal_version="AH2",
    default_action_timeout_ms=60000,
    default_navigation_timeout_ms=60000,
    kane_run_v4=True,
)

@testmu.test
async def test(page: Page):
    async with testmu.step('Navigate to https://kaneai-playground.lambdatest.io', instruction_id='32502a10-9c42-4742-87dc-1daaac020515'):
        await page.goto("https://kaneai-playground.lambdatest.io")


if __name__ == "__main__":
    testmu.run(test)