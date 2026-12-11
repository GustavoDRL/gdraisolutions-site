import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

test('renderiza home sem erro, overflow ou violação axe séria/crítica', async ({ page }) => {
  const runtimeErrors: string[] = [];
  page.on('console', message => {
    if (message.type() === 'error') runtimeErrors.push(message.text());
  });
  page.on('pageerror', error => runtimeErrors.push(error.message));

  await page.goto('/');
  await expect(page.locator('body')).toBeVisible();
  await expect(page.locator('main')).toBeVisible();

  const overflows = await page.locator('body').evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
  const accessibility = await new AxeBuilder({ page }).analyze();
  const blockingViolations = accessibility.violations.filter(item =>
    item.impact === 'serious' || item.impact === 'critical'
  );

  expect(runtimeErrors, runtimeErrors.join('\n')).toEqual([]);
  expect(overflows).toBe(false);
  expect(blockingViolations, JSON.stringify(blockingViolations, null, 2)).toEqual([]);
});

test('página de privacidade LGPD renderiza sem violações axe nem overflow', async ({ page }) => {
  const runtimeErrors: string[] = [];
  page.on('console', message => {
    if (message.type() === 'error') runtimeErrors.push(message.text());
  });
  page.on('pageerror', error => runtimeErrors.push(error.message));

  await page.goto('/privacidade.html');
  await expect(page.locator('h1')).toContainText('Política de Privacidade');
  await expect(page.locator('main')).toContainText('60.755.777/0001-98');
  await expect(page.locator('main')).toContainText('contato@gdraisolutions.com.br');
  await expect(page.locator('a[href="/"]').first()).toBeVisible();

  const overflows = await page.locator('body').evaluate(() => document.documentElement.scrollWidth > window.innerWidth);
  const accessibility = await new AxeBuilder({ page }).analyze();
  const blockingViolations = accessibility.violations.filter(item =>
    item.impact === 'serious' || item.impact === 'critical'
  );

  expect(runtimeErrors, runtimeErrors.join('\n')).toEqual([]);
  expect(overflows).toBe(false);
  expect(blockingViolations, JSON.stringify(blockingViolations, null, 2)).toEqual([]);
});

test('ASCII adapta o bitmap e pausa fora da apresentação', async ({ page }) => {
  await page.goto('/');
  const artwork = page.locator('.ascii-fingerprint-wrapper');
  await expect(artwork).toHaveAttribute('data-animation-state', /running|paused/);

  const bitmap = await artwork.locator('canvas').evaluate((element: HTMLCanvasElement) => ({
    width: element.width,
    height: element.height
  }));
  expect(bitmap.width).toBeGreaterThan(0);
  expect(bitmap.height).toBeGreaterThan(0);

  const viewport = page.viewportSize();
  expect(viewport).not.toBeNull();
  const expectedTier = viewport!.width < 640 || viewport!.height < 480 ? 'MOBILE' :
    viewport!.width < 1024 || viewport!.height < 720 ? 'TABLET' : 'DESKTOP';
  await expect(page.locator('.hud-top-tag')).toContainText(expectedTier);

  await page.locator('#showcase').scrollIntoViewIfNeeded();
  await expect(artwork).toHaveAttribute('data-animation-state', 'paused');
});

test('movimento reduzido entrega o hero decodificado sem trilho animado', async ({ page }) => {
  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.goto('/');

  await expect(page.locator('.hero-scroll-track')).toHaveClass(/reduced-motion/);
  await expect(page.locator('.hero-container')).toBeVisible();
  await expect(page.locator('.hero-headline')).toContainText('ENGENHARIA DE IA, DADOS E APLICATIVOS');
  await expect(page.locator('.ascii-layer')).toBeHidden();
});

test('tese principal permanece semanticamente real durante o ritual', async ({ page }) => {
  await page.goto('/');

  const heading = page.locator('.hero-headline');
  await expect(heading).toContainText('ENGENHARIA DE IA, DADOS E APLICATIVOS');
  await expect(heading).toContainText('SOLUÇÕES SOB MEDIDA PARA O SEU NEGÓCIO');
  await expect(page.locator('.hero-lead')).toBeVisible();

  const visualTruth = await heading.evaluate(element => ({
    text: element.innerText.replace(/\s+/g, ' ').trim(),
    textContent: element.textContent?.replace(/\s+/g, ' ').trim(),
    overlayCount: element.querySelectorAll('.decode-visual, [data-decode-visual]').length
  }));
  expect(visualTruth.text).toBe('ENGENHARIA DE IA, DADOS E APLICATIVOS SOLUÇÕES SOB MEDIDA PARA O SEU NEGÓCIO');
  expect(visualTruth.textContent?.replace(/\s/g, '')).toBe(visualTruth.text.replace(/\s/g, ''));
  expect(visualTruth.overlayCount).toBe(0);

  const viewport = page.viewportSize();
  if (viewport && (viewport.width <= 768 || viewport.height <= 620)) {
    const scrim = await page.locator('.hero-content').evaluate(element => getComputedStyle(element).backgroundColor);
    const alpha = Number(scrim.match(/rgba?\([^,]+,[^,]+,[^,]+(?:,\s*([\d.]+))?\)/)?.[1] ?? 1);
    expect(alpha, 'copy móvel/landscape precisa de scrim local opaco').toBeGreaterThanOrEqual(0.85);
  }

  const nestedInteractive = await page.locator('a button, button a').count();
  expect(nestedInteractive).toBe(0);

  const hero = page.locator('.hero-container');
  await expect(hero).toHaveAttribute('inert', '');
  await page.keyboard.press('Tab');
  const hiddenFocusViolation = await page.evaluate(() => {
    const container = document.querySelector<HTMLElement>('.hero-container');
    if (!container) return false;
    return Number(getComputedStyle(container).opacity) <= 0.3 && container.contains(document.activeElement);
  });
  expect(hiddenFocusViolation).toBe(false);
});

test('ritual mantém arte dominante, bounds responsivos e revela conteúdo no final', async ({ page }) => {
  await page.goto('/');
  const track = page.locator('.hero-scroll-track');
  const artwork = page.locator('.ascii-fingerprint-wrapper');
  const viewport = page.viewportSize()!;
  const trackHeight = await track.evaluate(element => element.getBoundingClientRect().height);
  expect(trackHeight / viewport.height).toBeGreaterThanOrEqual(viewport.height <= 620 ? 1.8 : 2.05);
  const geometry = await artwork.evaluate(element => ({
    width: Number((element as HTMLElement).dataset.artWidth), height: Number((element as HTMLElement).dataset.artHeight),
    cols: Number((element as HTMLElement).dataset.cols), rows: Number((element as HTMLElement).dataset.rows),
    centerX: Number((element as HTMLElement).dataset.artCenterX), centerY: Number((element as HTMLElement).dataset.artCenterY),
    gridBudget: Number((element as HTMLElement).dataset.gridBudget)
  }));
  expect(geometry.width / geometry.height).toBeCloseTo(0.70, 1);
  expect(geometry.width).toBeLessThanOrEqual(viewport.width * 0.925);
  expect(Math.abs(geometry.centerX - viewport.width / 2)).toBeLessThanOrEqual(1);
  expect(Math.abs(geometry.centerY - viewport.height / 2)).toBeLessThanOrEqual(1);
  expect(geometry.cols * geometry.rows).toBeLessThanOrEqual(geometry.gridBudget);
  const scrollRange = trackHeight - viewport.height;
  await page.evaluate(y => window.scrollTo(0, y), scrollRange * 0.45);
  await page.waitForTimeout(80);
  expect(Number(await page.locator('.ascii-layer').evaluate(el => getComputedStyle(el).opacity))).toBeGreaterThan(0.9);
  await expect(page.locator('.hero-container')).toHaveAttribute('aria-hidden', 'true');
  await page.evaluate(y => window.scrollTo(0, y), scrollRange * 0.9);
  await page.waitForTimeout(80);
  await expect(page.locator('.hero-container')).not.toHaveAttribute('aria-hidden', 'true');
});

test('resize live mantém centro, proporção, budget e campo ambiente', async ({ page }) => {
  await page.goto('/');
  const artwork = page.locator('.ascii-fingerprint-wrapper');
  for (const viewport of [{ width: 1440, height: 900 }, { width: 768, height: 1024 }, { width: 390, height: 844 }, { width: 844, height: 390 }]) {
    await page.setViewportSize(viewport);
    await expect.poll(() => artwork.getAttribute('data-art-center-x')).toBe(String(Math.round(viewport.width / 2)));
    const geometry = await artwork.evaluate(el => ({
      width: Number((el as HTMLElement).dataset.artWidth),
      height: Number((el as HTMLElement).dataset.artHeight),
      centerX: Number((el as HTMLElement).dataset.artCenterX),
      centerY: Number((el as HTMLElement).dataset.artCenterY),
      cols: Number((el as HTMLElement).dataset.cols),
      rows: Number((el as HTMLElement).dataset.rows),
      budget: Number((el as HTMLElement).dataset.gridBudget),
      ambient: Number((el as HTMLElement).dataset.ambientEdge),
      cellWidth: Number((el as HTMLElement).dataset.cellWidth),
      cellHeight: Number((el as HTMLElement).dataset.cellHeight),
      ridgeLeft: Number((el as HTMLElement).dataset.ridgeLeft),
      ridgeTop: Number((el as HTMLElement).dataset.ridgeTop),
      ridgeRight: Number((el as HTMLElement).dataset.ridgeRight),
      ridgeBottom: Number((el as HTMLElement).dataset.ridgeBottom),
      safeCells: Number((el as HTMLElement).dataset.safeCells)
    }));
    expect(geometry.width / geometry.height).toBeCloseTo(0.70, 1);
    expect(Math.abs(geometry.centerX - viewport.width / 2)).toBeLessThanOrEqual(1);
    expect(Math.abs(geometry.centerY - viewport.height / 2)).toBeLessThanOrEqual(1);
    expect(geometry.cols * geometry.rows).toBeLessThanOrEqual(geometry.budget);
    if (viewport.width >= 768) expect(geometry.ambient).toBeGreaterThan(0.25);
    else expect(geometry.ambient).toBeGreaterThan(0.2);
    const artLeft = geometry.centerX - geometry.width / 2;
    const artTop = geometry.centerY - geometry.height / 2;
    const artRight = geometry.centerX + geometry.width / 2;
    const artBottom = geometry.centerY + geometry.height / 2;
    expect(geometry.ridgeLeft - artLeft).toBeGreaterThanOrEqual(geometry.cellWidth * geometry.safeCells);
    expect(geometry.ridgeTop - artTop).toBeGreaterThanOrEqual(geometry.cellHeight * geometry.safeCells);
    expect(artRight - geometry.ridgeRight).toBeGreaterThanOrEqual(geometry.cellWidth * geometry.safeCells);
    expect(artBottom - geometry.ridgeBottom).toBeGreaterThanOrEqual(geometry.cellHeight * geometry.safeCells);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
    expect(overflow).toBeLessThanOrEqual(1);
  }
});

test('hover ASCII respeita pointer fine, leave, touch e movimento reduzido', async ({ page }) => {
  await page.goto('/');
  const artwork = page.locator('.ascii-fingerprint-wrapper');
  const supportsHover = await page.evaluate(() => matchMedia('(hover: hover) and (pointer: fine)').matches);
  const box = await artwork.boundingBox();
  expect(box).not.toBeNull();

  await page.mouse.move(box!.x + box!.width * 0.5, box!.y + box!.height * 0.44);
  await page.waitForTimeout(180);
  await expect(artwork).toHaveAttribute('data-hover-state', supportsHover ? 'active' : 'idle');

  await page.evaluate(() => window.dispatchEvent(new PointerEvent('pointerout', { pointerType: 'mouse' })));
  await page.waitForTimeout(220);
  await expect(artwork).toHaveAttribute('data-hover-state', 'idle');

  await page.evaluate(() => window.dispatchEvent(new PointerEvent('pointermove', { pointerType: 'touch', clientX: innerWidth / 2, clientY: innerHeight / 2 })));
  await page.waitForTimeout(80);
  await expect(artwork).toHaveAttribute('data-hover-state', 'idle');

  await page.emulateMedia({ reducedMotion: 'reduce' });
  await page.mouse.move(box!.x + box!.width * 0.5, box!.y + box!.height * 0.44);
  await expect(artwork).toHaveAttribute('data-hover-motion', 'static');
});

test('skip e Escape concluem o ritual mantendo foco e árvore sincronizados', async ({ page }) => {
  const hero = page.locator('.hero-container');
  for (const trigger of ['button', 'escape'] as const) {
    await page.goto('/');
    await page.evaluate(() => window.scrollTo(0, 0));
    await page.waitForTimeout(40);
    await expect(hero).toHaveAttribute('inert', '');
    if (trigger === 'button') await page.locator('.skip-btn').click();
    else await page.keyboard.press('Escape');
    await expect.poll(async () => Number(await hero.evaluate(el => getComputedStyle(el).opacity))).toBeGreaterThan(0.3);
    await expect(hero).not.toHaveAttribute('inert', '');
    await expect(hero).not.toHaveAttribute('aria-hidden', 'true');
  }
});

test('decodificação visual não muta texto DOM nem vaza glifos para AT', async ({ page }) => {
  await page.goto('/');
  const target = page.locator('#showcase .decode-on-scroll').first();
  const original = await target.textContent();
  await target.scrollIntoViewIfNeeded();
  await page.waitForTimeout(50);
  expect(await target.textContent()).toBe(original);
  const snapshot = await page.locator('#showcase').ariaSnapshot();
  expect(snapshot).not.toContain('░');
  expect(snapshot).not.toContain('▓');
});

test('tabs compostas funcionam por teclado e showcase executa Lab Basalt ID', async ({ page }) => {
  await page.goto('/');
  await page.locator('#showcase').scrollIntoViewIfNeeded();

  const aiTab = page.locator('#scenario-ai');
  const dataTab = page.locator('#scenario-data');
  await aiTab.focus();
  await page.keyboard.press('ArrowRight');
  await expect(dataTab).toBeFocused();
  await expect(dataTab).toHaveAttribute('aria-selected', 'true');
  await expect(page.locator('#scenario-panel')).toHaveAttribute('aria-labelledby', 'scenario-data');

  // Executa o Lab Basalt ID com avaliação booleana local e aviso explícito de P&D
  await page.locator('#scenario-basalt').click();
  await page.locator('#showcase .btn-biometric').click();
  await expect(page.locator('#showcase .outcome-text')).toContainText('idade >= 18 anos');
  await expect(page.locator('#showcase .impact-desc')).toContainText('projeto conceitual em desenvolvimento');

  // Navegação por teclado nas abas de arquitetura
  await page.locator('#arquitetura').scrollIntoViewIfNeeded();
  await page.locator('#snippet-ai').focus();
  await page.keyboard.press('End');
  await expect(page.locator('#snippet-basalt')).toBeFocused();
  await expect(page.locator('#snippet-basalt')).toHaveAttribute('aria-selected', 'true');
});

test('formulário de contato gera briefing local com mailto e cópia sem backend', async ({ page }) => {
  await page.goto('/');
  await page.locator('#contato').scrollIntoViewIfNeeded();

  await page.fill('#lead-name', 'Gustavo Lima');
  await page.fill('#lead-email', 'gustavo@exemplo.com.br');
  await page.fill('#lead-company', 'GDR Teste');
  await page.fill('#lead-notes', 'Automação de atendimento com IA.');
  await page.locator('#contato button[type="submit"]').click();

  await expect(page.getByText('Briefing Estruturado no Navegador')).toBeVisible();
  const mailto = page.locator('#contato a.mailto-btn');
  await expect(mailto).toHaveAttribute('href', /mailto:contato@gdraisolutions\.com\.br\?/);
  await expect(page.locator('#contato button.copy-chip')).toBeVisible();
});

test('controles primários mantêm alvo mínimo de 44px', async ({ page }) => {
  await page.goto('/');
  const selectors = ['.crt-toggle-btn', '.scenario-tab', '.btn-biometric', '.btn-reject', '.view-switch .switch-btn', '.switch-btn', '.mode-tab-btn'];
  for (const selector of selectors) {
    const targets = page.locator(selector);
    const count = await targets.count();
    for (let index = 0; index < count; index++) {
      const box = await targets.nth(index).boundingBox();
      if (box) {
        expect(box.height, `${selector} precisa ter >= 44px de altura`).toBeGreaterThanOrEqual(44);
      }
    }
  }
});
