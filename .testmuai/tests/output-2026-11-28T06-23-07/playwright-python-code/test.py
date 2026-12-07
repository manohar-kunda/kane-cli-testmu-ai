import os
import testmu
from testmu import expect, var, set_var
from playwright.async_api import Page

testmu.configure(
    build="ccdafa9d-b0c6-4e28-bb28-d98e61113874",
    name="Create Account and Transfer Funds",
    tc_id="TC-4",
    network=os.getenv("NETWORK", "false").lower() == "true",
    variables={"transfer_details_verified": "true"},
    auto_heal_version="AH2",
    default_action_timeout_ms=60000,
    default_navigation_timeout_ms=60000,
    kane_run_v4=True,
)

@testmu.test
async def test(page: Page):
    async with testmu.step('Navigate to https://qaplayground.com/bank/login', instruction_id='a64e1980-79d2-441c-a8b4-40a0ea74ca0b'):
        await page.goto("https://qaplayground.com/bank/login")
    
    async with testmu.step('Waiting while the login form is queued', instruction_id='cbf77606-7b4e-472b-8c3e-c44f8adc5e5c'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('Type "standard_user" into "Username"', instruction_id='a42c32fd-d957-428c-ae46-f28a2e1ef337'):
        element_0 = page.locator("internal:testid=[data-testid=\"login-username-input\"s]")
        
        await testmu.fill(element_0, "standard_user")
    
    async with testmu.step('Type "bank_sauce" into "Password"', instruction_id='784ff686-fb91-42dc-a8b7-365605640cb5'):
        element_1 = page.locator("internal:testid=[data-testid=\"login-password-input\"s]")
        
        await testmu.fill(element_1, "bank_sauce")
    
    async with testmu.step('Click "Sign in to SecureBank"', instruction_id='844b42b1-fd3a-4a7c-865f-0fdd53dc7459'):
        _loc_1 = page.locator("internal:testid=[data-testid=\"login-submit-btn\"s]")
        
        await _loc_1.click()
    
    async with testmu.step('Clicking Accounts in the left sidebar', instruction_id='fac47a27-4a1f-4553-b735-86ed481e0898'):
        _loc_2 = page.locator("internal:testid=[data-testid=\"sidebar-link-accounts\"s]")
        
        await _loc_2.click()
    
    async with testmu.step('Clicking Add Account in My Accounts section', instruction_id='ff865adb-9b35-4936-a5c3-59c7298c7629'):
        _loc_3 = page.locator("internal:testid=[data-testid=\"add-account-btn\"s]")
        
        await _loc_3.click()
    
    async with testmu.step('Waiting for the queued steps to start', instruction_id='2771504d-39a5-4579-9ba1-8eb01f232ef1'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('Type "Test" into "Account Name"', instruction_id='84bcca18-d5b4-4aad-9225-f0a586127a48'):
        element_2 = page.locator("internal:testid=[data-testid=\"account-form-name-input\"s]")
        
        await testmu.fill(element_2, "Test")
    
    async with testmu.step('Clicking account type combobox in Add New Account dialog', instruction_id='ae9131be-769e-4e1b-a7e5-536d4af2ec07'):
        _loc_4 = page.locator("internal:testid=[data-testid=\"account-form-type-select\"s]")
        
        await _loc_4.click()
    
    async with testmu.step('Clicking Savings in Account Type options list', instruction_id='b8c791e0-1bdd-434f-afd7-294963cb8e4e'):
        _loc_5 = page.locator("internal:role=option[name=\"Savings\"i]")
        
        await _loc_5.click()
    
    async with testmu.step('Waiting for the next plan step to load', instruction_id='ab5f6fec-8c5a-418f-8a89-598dab9868bd'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('Type "1000" into "0.00"', instruction_id='bac42b13-ede4-49ea-a409-c7538634b436'):
        element_3 = page.locator("internal:attr=[placeholder=\"0.00\"i]")
        
        await testmu.fill(element_3, "1000")
    
    async with testmu.step('Clicking accept the terms and conditions checkbox', instruction_id='799313a5-279c-472c-9b03-899ef376f7ef'):
        _loc_6 = page.locator("internal:testid=[data-testid=\"account-form-accept-terms-checkbox\"s]")
        
        await _loc_6.click()
    
    async with testmu.step('Clicking Add Account to submit the form and create the account', instruction_id='c17450fe-dd9e-47b7-9a64-5438bc23bbe5'):
        _loc_7 = page.locator("internal:testid=[data-testid=\"save-account-form-btn\"s]")
        
        await _loc_7.click()
    
    async with testmu.step('Clicking Transfer in the left navigation', instruction_id='eddf4caf-c29b-4151-9de4-65eb028a10d5'):
        _loc_8 = page.locator("internal:testid=[data-testid=\"sidebar-link-transfer\"s]")
        
        await _loc_8.click()
    
    async with testmu.step('Clicking From Account dropdown in the transfer form', instruction_id='c9a1936c-f15b-4a78-962c-a6b1773bf7c0'):
        _loc_9 = page.locator("internal:testid=[data-testid=\"transfer-from-select\"s]")
        
        await _loc_9.click()
    
    async with testmu.step('Clicking Everyday Checking as the source account', instruction_id='aaca6e52-00ce-4039-87ed-30ec40f07544'):
        _loc_10 = page.locator("internal:role=option[name=\"Everyday Checking — $\"i]")
        
        await _loc_10.click()
    
    async with testmu.step('Clicking the To Account destination account combobox', instruction_id='2fabe38c-b8cc-4fe9-8da3-98f72fce101f'):
        _loc_11 = page.locator("internal:testid=[data-testid=\"transfer-to-select\"s]")
        
        await _loc_11.click()
    
    async with testmu.step('Clicking the To Account dropdown option Test $1,000.00', instruction_id='c3523381-3f63-4f2f-b0fd-796296fa7b35'):
        _loc_12 = page.locator("internal:role=option[name=\"Test — $\"i]")
        
        await _loc_12.click()
    
    async with testmu.step('Waiting for Amount entry to be ready', instruction_id='851c803a-1a57-460c-b335-88f659d774d4'):
        await page.wait_for_timeout(1000)
    
    async with testmu.step('Type "500" into "Amount"', instruction_id='633a9ec7-e79e-42e8-8df8-a6bb8d312dcf'):
        element_4 = page.locator("internal:testid=[data-testid=\"transfer-amount-input\"s]")
        
        await testmu.fill(element_4, "500")
    
    async with testmu.step('Click "Review Transfer"', instruction_id='3016fe29-7c7e-4656-89cb-7e341be84d9d'):
        _loc_13 = page.locator("internal:testid=[data-testid=\"review-transfer-btn\"s]")
        
        await _loc_13.click()
    
    async with testmu.step('Verifying the transfer details in the confirmation dialog'):
        set_var('transfer_details_verified', await testmu.textual_analyzer(page, wrapped_js='(els) => {\n  const __m = {2: 0};\n  const el = (i) => els[__m[i]];\n  const __v = ((() => { const summary = el(2).querySelector(\'[data-testid="transfer-confirm-summary"]\'); if (!summary) return false; const rows = Array.from(summary.children, row => Array.from(row.querySelectorAll(\'span\'), s => s.innerText.trim())); return JSON.stringify(rows) === JSON.stringify([["From","Everyday Checking"],["To","Test"],["Amount","$500.00"],["Date","2026-11-28"]]); })());\n  return (typeof __v === \'boolean\' ? String(__v) : __v);\n}', locators=['internal:testid=[data-testid="transfer-confirm-dialog"s]'], query="whether the confirmation dialog's transfer summary lists the displayed source account, destination account, amount, and date", expected_value='true', needs_unit_conversion=False, operator='equals', transforms=[], condition='the transfer details are verified'))
    
    async with testmu.step('Assertion check', instruction_id='29335543-9690-4076-bbbc-73f7f027f14f'):
        await testmu.verify_assertion(page, 'Assertion check', {'operator': ['equals'], 'assertion_operands': [], 'left_operand': None, 'right_operand': None, 'operands': [], 'sub_results': [{'description': 'the transfer details are verified', 'passed': True, 'operator': 'equals', 'transforms': [], 'json_path': None, 'expected': 'true', 'extracted_value': '{{transfer_details_verified}}', 'store_key': 'transfer_details_verified', 'variable_refs': {'{{transfer_details_verified}}': 'true'}}], 'sub_checks': [{'description': 'the transfer details are verified', 'store_key': 'transfer_details_verified', 'expected_value': 'true', 'extracted_value': '{{transfer_details_verified}}', 'operator': 'equals', 'transforms': []}], 'composite_operator': 'and', 'claim': 'the transfer details are verified'})
    
    async with testmu.step('Clicking Confirm Transfer button', instruction_id='a9717377-d11f-45e8-bbdb-9058180658e4'):
        _loc_14 = page.locator("internal:testid=[data-testid=\"confirm-transfer-btn\"s]")
        
        await _loc_14.click()
    
    async with testmu.step('Clicking Back to Dashboard', instruction_id='bf9e4610-bf39-4569-813d-05a59df5537e'):
        _loc_15 = page.locator("internal:testid=[data-testid=\"back-to-dashboard-btn\"s]")
        
        await _loc_15.click()
    
    async with testmu.step('Clicking Dashboard in the left navigation', instruction_id='b7021109-1f94-4784-ae89-90a07777aa7d'):
        _loc_16 = page.locator("internal:testid=[data-testid=\"sidebar-link-dashboard\"s]")
        
        await _loc_16.click()


if __name__ == "__main__":
    testmu.run(test)