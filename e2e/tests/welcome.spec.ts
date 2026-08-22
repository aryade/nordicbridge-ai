import { test, expect } from '@playwright/test'

test('welcome page loads and displays key elements', async ({ page }) => {
  await page.goto('/')

  // Check for title
  const title = page.locator('h2')
  await expect(title).toContainText('Welcome to NordicBridge AI')

  // Check for CTA button
  const ctaButton = page.locator('button:has-text("Start Your Roadmap")')
  await expect(ctaButton).toBeVisible()

  // Check for feature cards
  const officialSourcesCard = page.locator(
    'text=All guidance sourced from Finnish authorities'
  )
  await expect(officialSourcesCard).toBeVisible()

  // Check for disclaimer
  const disclaimer = page.locator('text=NordicBridge AI is an information companion')
  await expect(disclaimer).toBeVisible()
})

test('opening questionnaire form shows modal', async ({ page }) => {
  await page.goto('/')

  // Click the CTA button
  const ctaButton = page.locator('button:has-text("Start Your Roadmap")')
  await ctaButton.click()

  // Check that the form modal appears
  const formTitle = page.locator('text=Let\'s Personalize Your Roadmap')
  await expect(formTitle).toBeVisible()

  // Check for form fields - use more specific selectors
  await expect(page.locator('label:has-text("Your nationality")')).toBeVisible()
  await expect(page.locator('label:has-text("Months until you move")')).toBeVisible()
  await expect(page.locator('label:has-text("Family situation")')).toBeVisible()
})

test('questionnaire form validation works', async ({ page }) => {
  await page.goto('/')

  // Open the form
  const ctaButton = page.locator('button:has-text("Start Your Roadmap")')
  await ctaButton.click()

  // Wait for modal to appear
  await page.waitForTimeout(500)

  // Check that submit button is initially disabled or works with all fields
  const submitButton = page.locator('button:has-text("Generate My Roadmap")')

  // Fill in all fields with actual form structure
  // Nationality
  await page.fill('input[placeholder="e.g., Indian"]', 'Indian')

  // Get all select elements in order
  const selects = page.locator('select')
  const selectCount = await selects.count()

  // Purpose (first select)
  if (selectCount >= 1) {
    await selects.nth(0).selectOption('work')
  }

  // Destination (second select - now a dropdown)
  if (selectCount >= 2) {
    await selects.nth(1).selectOption('Espoo')
  }

  // Arrival date
  const dateInput = page.locator('input[type="date"]')
  await dateInput.fill('2026-12-21')

  // Family status (third select)
  if (selectCount >= 3) {
    await selects.nth(2).selectOption('spouse')
  }

  // Residence permit (fourth select)
  if (selectCount >= 4) {
    await selects.nth(3).selectOption('not_applied')
  }

  // Language level (fifth select)
  if (selectCount >= 5) {
    await selects.nth(4).selectOption('none')
  }

  // Wait a bit for validation
  await page.waitForTimeout(300)

  // Now submit button should be enabled
  await expect(submitButton).toBeEnabled()
})

test('modal can be closed with cancel button', async ({ page }) => {
  await page.goto('/')

  // Open the form
  const ctaButton = page.locator('button:has-text("Start Your Roadmap")')
  await ctaButton.click()

  // Verify modal is visible
  const formTitle = page.locator('text=Let\'s Personalize Your Roadmap')
  await expect(formTitle).toBeVisible()

  // Click cancel button
  const cancelButton = page.locator('button:has-text("Cancel")')
  await cancelButton.click()

  // Modal should disappear
  await expect(formTitle).not.toBeVisible()
})
