import { test, expect } from '@playwright/test';

test.describe('Core', () => {
  test('homepage loads successfully', async ({ page }) => {
    await page.goto('/');
    await expect(page).toHaveURL('/');
  });

  test('title contains StadiumIQ', async ({ page }) => {
    await page.goto('/');
    await expect(page).toHaveTitle(/StadiumIQ/);
  });

  test('h1 visible on homepage', async ({ page }) => {
    await page.goto('/');
    const h1 = page.locator('h1');
    await expect(h1).toBeVisible();
    await expect(h1).toContainText('Stadium');
  });

  test('meta description exists', async ({ page }) => {
    await page.goto('/');
    const meta = page.locator('meta[name="description"]');
    await expect(meta).toHaveAttribute('content', /StadiumIQ/);
  });

  test('favicon link exists', async ({ page }) => {
    await page.goto('/');
    const favicon = page.locator('link[rel="icon"]');
    await expect(favicon).toHaveAttribute('href', '/favicon.svg');
  });
});

test.describe('Navigation', () => {
  test('nav has aria-label', async ({ page }) => {
    await page.goto('/');
    const nav = page.locator('nav[aria-label="Main navigation"]');
    await expect(nav).toBeVisible();
  });

  test('skip to content link in DOM', async ({ page }) => {
    await page.goto('/');
    const skipLink = page.locator('a[href="#main-content"]');
    await expect(skipLink).toBeAttached();
  });

  test('all 4 nav links present', async ({ page }) => {
    await page.goto('/');
    const nav = page.locator('nav');
    await expect(nav.locator('a[href="/"]')).toBeAttached();
    await expect(nav.locator('a[href="/fan"]')).toBeAttached();
    await expect(nav.locator('a[href="/staff"]')).toBeAttached();
    await expect(nav.locator('a[href="/accessibility"]')).toBeAttached();
  });

  test('CTA buttons visible on home', async ({ page }) => {
    await page.goto('/');
    const main = page.locator('main');
    await expect(main.locator('a[href="/fan"]')).toBeVisible();
    await expect(main.locator('a[href="/staff"]').first()).toBeVisible();
  });
});

test.describe('Accessibility', () => {
  test('html lang=en', async ({ page }) => {
    await page.goto('/');
    const html = page.locator('html');
    await expect(html).toHaveAttribute('lang', 'en');
  });

  test('viewport meta exists', async ({ page }) => {
    await page.goto('/');
    const meta = page.locator('meta[name="viewport"]');
    await expect(meta).toBeAttached();
  });

  test('OG meta title exists', async ({ page }) => {
    await page.goto('/');
    const meta = page.locator('meta[property="og:title"]');
    await expect(meta).toBeAttached();
  });

  test('SVG elements present', async ({ page }) => {
    await page.goto('/fan');
    // Wait for the Stadium Map tab to be active and SVG to render
    await page.waitForTimeout(1000);
    const svg = page.locator('svg[role="img"]').first();
    await expect(svg).toBeAttached();
  });
});

test.describe('Pages', () => {
  test('/fan loads', async ({ page }) => {
    await page.goto('/fan');
    const h1 = page.locator('h1');
    await expect(h1).toContainText('Fan Assistant');
  });

  test('/staff loads', async ({ page }) => {
    await page.goto('/staff');
    const h1 = page.locator('h1');
    await expect(h1).toContainText('Staff Portal');
  });

  test('/accessibility loads', async ({ page }) => {
    await page.goto('/accessibility');
    const h1 = page.locator('h1');
    await expect(h1).toContainText('Accessibility');
  });

  test('dashboard handles route correctly', async ({ page }) => {
    await page.goto('/');
    await page.click('nav a[href="/fan"]');
    await expect(page).toHaveURL(/.*\/fan/);
  });
});

test.describe('Performance', () => {
  test('homepage loads under 5s', async ({ page }) => {
    const start = Date.now();
    await page.goto('/');
    await page.waitForSelector('h1');
    const end = Date.now();
    expect(end - start).toBeLessThan(5000);
  });

  test('/fan loads under 5s', async ({ page }) => {
    const start = Date.now();
    await page.goto('/fan');
    await page.waitForSelector('h1');
    const end = Date.now();
    expect(end - start).toBeLessThan(5000);
  });

  test('no console errors on load', async ({ page }) => {
    const errors = [];
    page.on('console', msg => {
      if (msg.type() === 'error') {
        // ignore 404s for API since backend might not be running in test
        if (!msg.text().includes('Failed to load resource')) {
          errors.push(msg.text());
        }
      }
    });
    await page.goto('/');
    expect(errors.length).toBe(0);
  });
});
