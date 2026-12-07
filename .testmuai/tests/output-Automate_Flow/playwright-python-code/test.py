import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="14f344fb-f71a-4850-927b-969cf0b3f95a",
    name="Complete Natural Language Automation Walkthrough",
    tc_id="TC-7",
    network=os.getenv("NETWORK", "false").lower() == "true",
    auto_heal_version="AH2",
    default_action_timeout_ms=60000,
    default_navigation_timeout_ms=60000,
    kane_run_v4=True,
)

@testmu.test
async def test(page: Page):
    async with testmu.step('Navigate to https://kaneai-playground.lambdatest.io', instruction_id='8286b0c4-afe5-4ca1-8c6e-41c46f821374'):
        await page.goto("https://kaneai-playground.lambdatest.io")
    
    async with testmu.step('Clicking next to notification status in Enable Notification group', instruction_id='27aaf7b4-aa4f-442c-8586-e0cd877beb88'):
        _loc_1 = page.locator("#switch")
        
        await _loc_1.click()
    
    async with testmu.step('Clicking Safari in the Choose Environment list', instruction_id='1ebb9242-e35c-44ba-a3fa-b6c95e384f26'):
        _loc_2 = page.locator("internal:text=\"Safari\"s")
        
        await _loc_2.click()
    
    async with testmu.step('Clicking Mobile App in the Platform tablist', instruction_id='e211d05c-219c-4bc8-a50e-5148000f120f'):
        _loc_3 = page.locator("internal:role=tab[name=\"Mobile App\"i]")
        
        await _loc_3.click()
    
    async with testmu.step('Waiting for queued steps to complete', instruction_id='2230b745-5f87-446c-95af-10ca8282f1f0'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('Type "test@example.com" into "textbox"', instruction_id='3b688099-558c-4c36-84ce-006302302414'):
        element_0 = page.locator("internal:attr=[placeholder=\"Enter email here\"i]")
        
        await testmu.fill(element_0, "test@example.com")
    
    async with testmu.step('Waiting for queued plan steps to be executed', instruction_id='8c8dc1dd-01b7-4f95-84df-c9e4e208d5cd'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('Type "password" into "textbox"', instruction_id='4c1eff1f-ee46-447d-8f21-381b12524154'):
        element_1 = page.locator("internal:attr=[placeholder=\"Enter password here\"i]")
        
        await testmu.fill(element_1, "password")
    
    async with testmu.step('Clicking Submit to complete the guided automation steps', instruction_id='97371ba4-afd7-40fc-a470-80a7fdd00948'):
        _loc_4 = page.locator("internal:role=button[name=\"Submit\"i]")
        
        await _loc_4.click()


if __name__ == "__main__":
    testmu.run(test)