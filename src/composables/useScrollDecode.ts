import { ref, onMounted, onUnmounted } from 'vue';

const GLYPHS = '01#%*+<>_[]/░▒▓█&@$§';

interface DecodeItem {
  element: HTMLElement;
  originalText: string;
  graphemes: string[];
  originalAriaLabel: string | null;
  progress: number;
  nearby: boolean;
}

export const isDecodeActive = ref(true);
let globalItems: DecodeItem[] = [];

function splitGraphemes(text: string) {
  const Segmenter = (Intl as unknown as { Segmenter?: new (locale: string, options: { granularity: 'grapheme' }) => { segment(value: string): Iterable<{ segment: string }> } }).Segmenter;
  if (Segmenter) {
    const segmenter = new Segmenter('pt-BR', { granularity: 'grapheme' });
    return Array.from(segmenter.segment(text), part => part.segment);
  }
  return Array.from(text);
}

function scrambledText(graphemes: string[], progress: number) {
  const revealedCount = Math.floor(progress * graphemes.length);
  return graphemes.map((character, index) => {
    if (/\s/.test(character) || index < revealedCount) return character;
    return GLYPHS[(index * 17 + Math.floor(progress * 29)) % GLYPHS.length];
  }).join('');
}

function settle(item: DecodeItem) {
  item.progress = 1;
  item.element.classList.remove('decoding-active');
  item.element.classList.add('decoded-settled');
  item.element.removeAttribute('data-decode-visual');
  if (item.originalAriaLabel === null) item.element.removeAttribute('aria-label');
  else item.element.setAttribute('aria-label', item.originalAriaLabel);
}

export function toggleDecode() {
  isDecodeActive.value = !isDecodeActive.value;
  if (!isDecodeActive.value) globalItems.forEach(settle);
  else {
    globalItems.forEach(item => { item.progress = 0; item.nearby = true; item.element.classList.remove('decoded-settled'); });
  }
  if (typeof window !== 'undefined') window.dispatchEvent(new CustomEvent('gdr:decode-toggle'));
}

export function useScrollDecode() {
  let rafId: number | null = null;
  let observer: IntersectionObserver | null = null;
  let motionQuery: MediaQueryList | null = null;

  function updateDecodedStates() {
    rafId = null;
    if (!isDecodeActive.value || motionQuery?.matches) {
      globalItems.forEach(settle);
      return;
    }

    const windowHeight = window.innerHeight;
    const scrollBottom = windowHeight + window.scrollY;
    const docHeight = document.documentElement.scrollHeight;
    const isNearBottom = scrollBottom >= docHeight - 80;

    // Batch every geometry read before any DOM write to avoid forced reflow loops.
    const readings = globalItems.map((item) => {
      if (!item.nearby || item.progress >= 1 || !item.element.isConnected) return null;
      return { item, rect: item.element.getBoundingClientRect() };
    });

    for (const reading of readings) {
      if (!reading) continue;
      const { item, rect } = reading;
      const enterPoint = windowHeight * 0.98;
      const completePoint = windowHeight * 0.65;
      let next = (enterPoint - rect.top) / (enterPoint - completePoint);
      next = Math.max(0, Math.min(1, next));
      if (rect.bottom < completePoint || (isNearBottom && rect.top < windowHeight)) next = 1;
      item.progress = Math.max(item.progress, next);

      if (item.progress >= 1) {
        settle(item);
      } else {
        item.element.dataset.decodeVisual = scrambledText(item.graphemes, item.progress);
        // Generated pseudo-content is exposed by some browser accessibility
        // trees. Pin the accessible name to the unchanged source text.
        item.element.setAttribute('aria-label', item.originalText);
        item.element.classList.add('decoding-active');
        item.element.classList.remove('decoded-settled');
      }
    }
  }

  function scheduleUpdate() {
    if (!rafId) rafId = requestAnimationFrame(updateDecodedStates);
  }

  function registerTargets() {
    const candidates = Array.from(document.querySelectorAll<HTMLElement>(
      '.decode-on-scroll, main section h2, main section h3, main section h4, main section .section-desc, main section .section-subtitle'
    )).filter(element => !element.closest('header, nav, button, a, input, textarea, select, code, pre, [role="status"], [aria-live], .ascii-hud, .zkp-ticker-box'));
    candidates.forEach(element => element.classList.add('decode-on-scroll'));
    globalItems = Array.from(new Set(candidates))
      .map((element) => {
        const originalText = element.textContent?.trim() || '';
        return { element, originalText, graphemes: splitGraphemes(originalText), originalAriaLabel: element.getAttribute('aria-label'), progress: 0, nearby: false };
      })
      .filter((item) => item.originalText.length > 1);

    observer = new IntersectionObserver((entries) => {
      for (const entry of entries) {
        const item = globalItems.find((candidate) => candidate.element === entry.target);
        if (item) item.nearby = entry.isIntersecting;
      }
      scheduleUpdate();
    }, { rootMargin: '35% 0px 35% 0px' });
    globalItems.forEach((item) => observer?.observe(item.element));
    scheduleUpdate();
  }

  function onMotionPreferenceChange() { scheduleUpdate(); }

  onMounted(() => {
    motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
    motionQuery.addEventListener('change', onMotionPreferenceChange);
    requestAnimationFrame(registerTargets);
    window.addEventListener('scroll', scheduleUpdate, { passive: true });
    window.addEventListener('resize', scheduleUpdate, { passive: true });
    window.addEventListener('gdr:decode-toggle', scheduleUpdate);
  });

  onUnmounted(() => {
    window.removeEventListener('scroll', scheduleUpdate);
    window.removeEventListener('resize', scheduleUpdate);
    window.removeEventListener('gdr:decode-toggle', scheduleUpdate);
    motionQuery?.removeEventListener('change', onMotionPreferenceChange);
    observer?.disconnect();
    if (rafId) cancelAnimationFrame(rafId);
    globalItems = [];
  });
}
