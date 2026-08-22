import { test, expect } from '@playwright/test'

test('complete questionnaire and view roadmap', async ({ page }) => {
  await page.goto('/')

  // Click the CTA button
  const ctaButton = page.locator('button:has-text("Start Your Roadmap")')
  await ctaButton.click()

  // Check that the form modal appears
  const formTitle = page.locator('text=Let\'s Personalize Your Roadmap')
  await expect(formTitle).toBeVisible()

  // Fill in all form fields
  await page.fill('input[placeholder="e.g., Indian"]', 'Indian')

  // Set arrival date
  const dateInput = page.locator('input[type="date"]')
  await dateInput.fill('2026-11-21')

  // Fill remaining selects in order:
  // 1. Purpose (work/study/research)
  // 2. Destination city
  // 3. Family status
  // 4. Residence permit status
  // 5. Language level
  const selects = page.locator('select')
  const selectCount = await selects.count()

  if (selectCount >= 1) {
    await selects.nth(0).selectOption('work') // Purpose
  }
  if (selectCount >= 2) {
    await selects.nth(1).selectOption('Espoo') // Destination
  }
  if (selectCount >= 3) {
    await selects.nth(2).selectOption('spouse') // Family status
  }
  if (selectCount >= 4) {
    await selects.nth(3).selectOption('not_applied') // Residence permit
  }
  if (selectCount >= 5) {
    await selects.nth(4).selectOption('none') // Language level
  }

  // Submit the form
  const submitButton = page.locator('button:has-text("Generate My Roadmap")')
  await submitButton.click()

  // Wait for roadmap page to load fully
  await page.waitForTimeout(1500)

  // Check that we're on the roadmap page - use h1 selector for more specificity
  const roadmapTitle = page.locator('h1:has-text("Your Relocation Roadmap")')
  await expect(roadmapTitle).toBeVisible({ timeout: 10000 })

  // Verify profile summary is displayed - check the header text area
  const headerText = page.locator('p:has-text("Personalized guidance for")')
  await expect(headerText).toBeVisible()

  // Verify progress bar is visible
  const progressBar = page.locator('text=Progress')
  await expect(progressBar).toBeVisible()

  // Verify phase filters are present
  const beforeArrivalButton = page.locator('button:has-text("Before Arrival")').first()
  await expect(beforeArrivalButton).toBeVisible()

  // Verify tasks are displayed
  const taskCards = page.locator('[class*="shadow p-6 mb-4"]')
  const taskCount = await taskCards.count()
  expect(taskCount).toBeGreaterThan(0)
})

test('can mark task as complete', async ({ page }) => {
  await page.goto('/')

  // Quick questionnaire submission
  const ctaButton = page.locator('button:has-text("Start Your Roadmap")')
  await ctaButton.click()

  await page.fill('input[placeholder="e.g., Indian"]', 'Indian')

  const dateInput = page.locator('input[type="date"]')
  await dateInput.fill('2026-11-21')

  const selects = page.locator('select')
  await selects.nth(0).selectOption('work') // Purpose
  await selects.nth(1).selectOption('Espoo') // Destination
  await selects.nth(2).selectOption('spouse') // Family status
  await selects.nth(3).selectOption('not_applied') // Residence permit
  await selects.nth(4).selectOption('none') // Language level

  const submitButton = page.locator('button:has-text("Generate My Roadmap")')
  await submitButton.click()

  // Wait for roadmap to load
  await page.waitForTimeout(2000)
  await expect(page.locator('text=Your Relocation Roadmap')).toBeVisible({ timeout: 5000 })

  // Find first task and mark as complete
  const markCompleteButtons = page.locator('button:has-text("Mark as Complete")')
  if (await markCompleteButtons.count() > 0) {
    await markCompleteButtons.first().click()

    // Check that button changed to completed state
    const completedButtons = page.locator('button:has-text("✓ Completed")')
    expect(await completedButtons.count()).toBeGreaterThan(0)
  }
})

test('phase filter works', async ({ page }) => {
  await page.goto('/')

  // Quick submission
  const ctaButton = page.locator('button:has-text("Start Your Roadmap")')
  await ctaButton.click()

  await page.fill('input[placeholder="e.g., Indian"]', 'Indian')

  const dateInput = page.locator('input[type="date"]')
  await dateInput.fill('2026-11-21')

  const selects = page.locator('select')
  await selects.nth(0).selectOption('work') // Purpose
  await selects.nth(1).selectOption('Espoo') // Destination
  await selects.nth(2).selectOption('spouse') // Family status
  await selects.nth(3).selectOption('not_applied') // Residence permit
  await selects.nth(4).selectOption('none') // Language level

  const submitButton = page.locator('button:has-text("Generate My Roadmap")')
  await submitButton.click()

  await page.waitForTimeout(1000)
  await expect(page.locator('h1:has-text("Your Relocation Roadmap")')).toBeVisible({ timeout: 10000 })

  // Click on different phase filter button
  const firstWeekButton = page.locator('button:has-text("First Week")').first()
  await firstWeekButton.click()

  // Verify phase change - check for task count text for First Week
  const firstWeekTaskText = page.locator('text=tasks for First Week')
  await expect(firstWeekTaskText).toBeVisible()
})

test('source links are present and valid', async ({ page }) => {
  await page.goto('/')

  const ctaButton = page.locator('button:has-text("Start Your Roadmap")')
  await ctaButton.click()

  await page.fill('input[placeholder="e.g., Indian"]', 'Indian')

  const dateInput = page.locator('input[type="date"]')
  await dateInput.fill('2026-11-21')

  const selects = page.locator('select')
  await selects.nth(0).selectOption('work') // Purpose
  await selects.nth(1).selectOption('Espoo') // Destination
  await selects.nth(2).selectOption('spouse') // Family status
  await selects.nth(3).selectOption('not_applied') // Residence permit
  await selects.nth(4).selectOption('none') // Language level

  const submitButton = page.locator('button:has-text("Generate My Roadmap")')
  await submitButton.click()

  await page.waitForTimeout(2000)
  await expect(page.locator('text=Your Relocation Roadmap')).toBeVisible({ timeout: 5000 })

  // Check for source links
  const sourceLinks = page.locator('a:has-text("View official source →")')
  expect(await sourceLinks.count()).toBeGreaterThan(0)

  // Verify links have href attribute
  const firstLink = sourceLinks.first()
  const href = await firstLink.getAttribute('href')
  expect(href).toBeTruthy()
  expect(href).toContain('http')
})
