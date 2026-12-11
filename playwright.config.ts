import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './e2e',
  outputDir: './quality/artifacts/playwright/results',
  reporter: [['list'], ['html', {
    outputFolder: './quality/artifacts/playwright/report',
    open: 'never'
  }]],
  retries: 0,
  fullyParallel: false,
  use: {
    baseURL: 'http://127.0.0.1:4173',
    browserName: 'chromium',
    trace: 'retain-on-failure'
  },
  projects: [
    { name: 'mobile-320x568', use: { viewport: { width: 320, height: 568 } } },
    { name: 'mobile-390x844', use: { viewport: { width: 390, height: 844 } } },
    { name: 'tablet-768x1024', use: { viewport: { width: 768, height: 1024 } } },
    { name: 'mobile-landscape-844x390', use: { viewport: { width: 844, height: 390 } } },
    { name: 'desktop-1024x768', use: { viewport: { width: 1024, height: 768 } } },
    { name: 'desktop-1440x900', use: { viewport: { width: 1440, height: 900 } } }
  ],
  webServer: {
    command: 'npm run preview -- --host 127.0.0.1 --port 4173',
    url: 'http://127.0.0.1:4173',
    reuseExistingServer: !process.env.CI,
    timeout: 30_000
  }
});
