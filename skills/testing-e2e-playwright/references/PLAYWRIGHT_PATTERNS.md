# Playwright Patterns Guide

> Freshness: Verify Playwright APIs and configuration against https://playwright.dev/docs/ before adoption. Playwright releases frequently with potential breaking changes.

## Selector Best Practices

### Priority order (most stable to least)
1. **Role selectors**: `page.getByRole('button', { name: 'Submit' })` -- accessible, resilient.
2. **Test IDs**: `page.getByTestId('submit-btn')` -- stable, team-controlled.
3. **Text/label**: `page.getByText('Welcome')`, `page.getByLabel('Email')` -- user-visible.
4. **CSS/XPath**: `page.locator('.btn-primary')` -- fragile, last resort.

### Anti-patterns to avoid
- Auto-generated class names (e.g., `css-1a2b3c`): break on rebuild.
- Nth-child selectors: break when DOM order changes.
- XPath with deep nesting: unmaintainable.
- `page.locator('#id')` when the ID is auto-generated.

### Stable test ID convention
```html
<!-- In application code -->
<button data-testid="checkout-submit">Place Order</button>
```
```typescript
// In test
await page.getByTestId('checkout-submit').click();
```
Use `data-testid` attribute; strip from production builds if desired.

## Page Object Model (POM)

### Structure convention
```
e2e/
  pages/
    login.page.ts
    dashboard.page.ts
    checkout.page.ts
  components/
    navbar.component.ts
    modal.component.ts
  fixtures/
    auth.fixture.ts
  tests/
    checkout.spec.ts
    dashboard.spec.ts
```

### POM rules
- A page object only where several tests share the same page or component; otherwise inline locators.
- Encapsulate selectors and user actions.
- Methods return void or the next page object (for navigation).
- Do NOT put assertions in POMs -- keep them in test files.
- Use TypeScript for type safety and autocompletion.

### Composition over inheritance
```typescript
// Compose shared components into pages
export class CheckoutPage {
  readonly navbar: NavbarComponent;
  readonly cart: CartComponent;

  constructor(private page: Page) {
    this.navbar = new NavbarComponent(page);
    this.cart = new CartComponent(page.getByTestId('cart-panel'));
  }
}
```

## Authentication Patterns

### Storage state (recommended)
```typescript
// Global setup: login once, save state
const authFile = '.auth/user.json';

setup('authenticate', async ({ page }) => {
  await page.goto('/login');
  await page.getByLabel('Email').fill(process.env.TEST_USER_EMAIL!);
  await page.getByLabel('Password').fill(process.env.TEST_USER_PASSWORD!);
  await page.getByRole('button', { name: 'Sign in' }).click();
  await page.waitForURL('/dashboard');
  await page.context().storageState({ path: authFile });
});
```

### Multi-role testing
```typescript
// playwright.config.ts
projects: [
  { name: 'setup', testMatch: /auth\.setup\.ts/ },
  { name: 'admin', use: { storageState: '.auth/admin.json' }, dependencies: ['setup'] },
  { name: 'member', use: { storageState: '.auth/member.json' }, dependencies: ['setup'] },
]
```

### API-based auth (faster alternative)
```typescript
// Skip UI login; set auth token directly
const token = await getTestToken({ role: 'admin' });
await page.context().addCookies([{ name: 'session', value: token, url: baseURL }]);
```

## Changed-flow example: failed save, kept input, retry, persisted readback

```typescript
test('a rejected save keeps the input and a retry persists it', async ({ page }) => {
  await page.goto('/settings/profile');
  await page.getByLabel('Display name').fill('Ada Lovelace');

  // fail the first save at the network boundary; later requests go through
  let failed = false;
  await page.route('**/api/profile', (route) => {
    if (route.request().method() === 'PUT' && !failed) {
      failed = true;
      return route.fulfill({ status: 500, json: { error: 'unavailable' } });
    }
    return route.continue();
  });

  await page.getByRole('button', { name: 'Save' }).click();
  await expect(page.getByRole('alert')).toContainText(/could not save/i);
  await expect(page.getByLabel('Display name')).toHaveValue('Ada Lovelace'); // input preserved

  await page.getByRole('button', { name: 'Save' }).click(); // retry
  await expect(page.getByRole('status')).toContainText(/saved/i);

  await page.reload(); // readback from the backend, not the page state
  await expect(page.getByLabel('Display name')).toHaveValue('Ada Lovelace');
});
```

The mocked 500 proves the UI's handling of a failure; the readback after reload proves the real backend stored the value. Run the same flow once without the route to prove the success path.

Sharding a large suite is a runner flag: `npx playwright test --shard=1/4`; merge the blob reports with `npx playwright merge-reports`. A project that runs its tests in a hosted pipeline keeps its own configuration.

## Accessibility with axe-core

### Setup
```bash
npm install -D @axe-core/playwright
```

### Usage in tests
```typescript
import AxeBuilder from '@axe-core/playwright';

test('page meets WCAG 2.2 AA', async ({ page }) => {
  await page.goto('/dashboard');
  // Tags are not cumulative: wcag2a/wcag2aa alone cover only WCAG 2.0, and the
  // Playwright page lists only up to wcag21aa. wcag22aa is a valid axe-core tag
  // (axe-core doc/API.md, checked 2026-11-03).
  const results = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();
  expect(results.violations).toEqual([]);
});
```

### Integrate into every page test
```typescript
// Shared fixture
async function checkAccessibility(page: Page) {
  const { violations } = await new AxeBuilder({ page })
    .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
    .analyze();
  expect(violations).toEqual([]);
}
```

`.exclude('<selector>')` is an exception, not a default: it stops every rule from running on that element and its descendants (Playwright accessibility-testing page, checked 2026-11-03). Use it only for a third-party widget you cannot change, comment the owner and reason, and verify the widget's keyboard and label behavior separately.

## Server lifecycle

- Bind the app under test to `127.0.0.1`.
- Record the PID of the process you launch and stop only that process by its exact PID. Never kill by name or by port: another run may own that process or port.

## Official Documentation Links
- Playwright docs: https://playwright.dev/docs/
- Playwright test runner: https://playwright.dev/docs/test-intro
- Locators guide: https://playwright.dev/docs/locators
- Visual comparisons: https://playwright.dev/docs/test-snapshots
- Authentication: https://playwright.dev/docs/auth
- CI: https://playwright.dev/docs/ci
- axe-core Playwright: https://github.com/dequelabs/axe-core-npm/tree/develop/packages/playwright
