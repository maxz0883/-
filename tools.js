/* Vitalis Predict — local, browser-only privacy tools. */
(function () {
  'use strict';

  function ready() {
    const $ = (id) => document.getElementById(id);
    let toastTimer;
    function toast(message) {
      if (typeof window.vitalisToast === 'function') {
        window.vitalisToast(message);
        return;
      }
      const element = $('toast');
      if (!element) return;
      element.textContent = message;
      element.classList.add('show');
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => element.classList.remove('show'), 3200);
    }

    // Accessible tab controls, including arrow-key navigation.
    const root = $('tools') || document;
    const tabs = Array.from(root.querySelectorAll('[data-tool-tab]'));
    const panels = Array.from(root.querySelectorAll('[data-tool-panel]'));
    function activateTab(tab, focus) {
      const selected = tab.dataset.toolTab;
      tabs.forEach((item) => {
        const active = item === tab;
        item.classList.toggle('active', active);
        item.setAttribute('aria-selected', String(active));
        item.tabIndex = active ? 0 : -1;
      });
      panels.forEach((panel) => {
        const active = panel.dataset.toolPanel === selected;
        panel.classList.toggle('active', active);
        panel.hidden = !active;
      });
      if (focus) tab.focus();
    }
    tabs.forEach((tab, index) => {
      tab.setAttribute('role', 'tab');
      if (tab.tagName === 'BUTTON') tab.type = 'button';
      const panel = panels.find((item) => item.dataset.toolPanel === tab.dataset.toolTab);
      if (panel) {
        tab.id = tab.id || 'tool-tab-' + tab.dataset.toolTab;
        panel.id = panel.id || 'tool-panel-' + tab.dataset.toolTab;
        tab.setAttribute('aria-controls', panel.id);
        panel.setAttribute('role', 'tabpanel');
        panel.setAttribute('aria-labelledby', tab.id);
      }
      tab.addEventListener('click', () => activateTab(tab, false));
      tab.addEventListener('keydown', (event) => {
        let next;
        if (event.key === 'ArrowRight') next = (index + 1) % tabs.length;
        else if (event.key === 'ArrowLeft') next = (index - 1 + tabs.length) % tabs.length;
        else if (event.key === 'Home') next = 0;
        else if (event.key === 'End') next = tabs.length - 1;
        else return;
        event.preventDefault();
        activateTab(tabs[next], true);
      });
    });
    if (tabs.length) activateTab(tabs.find((tab) => tab.classList.contains('active')) || tabs[0], false);

    // Rejection sampling avoids modulo bias. No password leaves this page.
    const lowercase = 'abcdefghjkmnpqrstuvwxyz';
    const uppercase = 'ABCDEFGHJKMNPQRSTUVWXYZ';
    const digits = '23456789';
    const symbols = '!@#$%&*+-=?';
    function randomIndex(max) {
      if (!window.crypto || typeof window.crypto.getRandomValues !== 'function') {
        throw new Error('Secure randomness is unavailable');
      }
      const buffer = new Uint32Array(1);
      const bound = 4294967296 - (4294967296 % max);
      do { window.crypto.getRandomValues(buffer); } while (buffer[0] >= bound);
      return buffer[0] % max;
    }
    function makePassword() {
      const output = $('password-output');
      const slider = $('password-length');
      if (!output || !slider) return;
      const requested = Number.parseInt(slider.value, 10);
      const length = Math.min(40, Math.max(12, Number.isFinite(requested) ? requested : 20));
      slider.value = String(length);
      if ($('length-value')) $('length-value').textContent = String(length);
      const groups = [lowercase];
      if ($('include-upper')?.checked) groups.push(uppercase);
      if ($('include-digits')?.checked) groups.push(digits);
      if ($('include-symbols')?.checked) groups.push(symbols);
      const alphabet = groups.join('');
      try {
        const result = groups.map((group) => group[randomIndex(group.length)]);
        while (result.length < length) result.push(alphabet[randomIndex(alphabet.length)]);
        for (let index = result.length - 1; index > 0; index -= 1) {
          const other = randomIndex(index + 1);
          [result[index], result[other]] = [result[other], result[index]];
        }
        output.value = result.join('');
        const entropy = Math.floor(length * Math.log2(alphabet.length));
        const score = Math.min(100, Math.round(entropy / 120 * 100));
        const strength = $('password-strength');
        if (strength) {
          strength.style.width = score + '%';
          strength.style.setProperty('--strength', score + '%');
          strength.setAttribute('aria-valuenow', String(score));
          strength.dataset.level = entropy >= 96 ? 'high' : entropy >= 72 ? 'good' : 'medium';
          if (strength.tagName === 'PROGRESS' || strength.tagName === 'METER') {
            strength.max = 100;
            strength.value = score;
          }
        }
        if ($('password-strength-label')) {
          $('password-strength-label').textContent = entropy >= 96 ? 'Очень высокая сложность' : entropy >= 72 ? 'Высокая сложность' : 'Умеренная сложность';
        }
        if ($('password-note')) {
          $('password-note').textContent = 'Сгенерирован на вашем устройстве. Оценка приблизительная: используйте уникальный пароль и двухфакторную аутентификацию.';
        }
      } catch (error) {
        output.value = '';
        if ($('password-note')) $('password-note').textContent = 'Браузер не поддерживает безопасную генерацию. Откройте сайт в современном браузере.';
        toast('Безопасный генератор недоступен в этом браузере');
      }
    }
    $('generate-password')?.addEventListener('click', makePassword);
    $('password-length')?.addEventListener('input', makePassword);
    ['include-upper', 'include-digits', 'include-symbols'].forEach((id) => $(id)?.addEventListener('change', makePassword));
    $('copy-password')?.addEventListener('click', async () => {
      const output = $('password-output');
      if (!output?.value) return;
      let copied = false;
      try {
        if (navigator.clipboard?.writeText) {
          await navigator.clipboard.writeText(output.value);
          copied = true;
        }
      } catch (_) { /* File URLs may not expose the Clipboard API. */ }
      if (!copied) {
        const previousFocus = document.activeElement;
        output.focus();
        output.select();
        output.setSelectionRange(0, output.value.length);
        try { copied = document.execCommand('copy'); } catch (_) { copied = false; }
        previousFocus?.focus();
      }
      toast(copied ? 'Пароль скопирован' : 'Выделите пароль и скопируйте его вручную');
    });
    makePassword();

    // Pattern matching is a demonstration, not an exhaustive DLP scanner.
    const redactInput = $('redact-input');
    function redact() {
      if (!redactInput || !$('redact-output')) return;
      let count = 0;
      let value = redactInput.value;
      value = value.replace(/\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b/gi, () => {
        count += 1;
        return '[EMAIL СКРЫТ]';
      });
      value = value.replace(/\b(?:\d{1,3}\.){3}\d{1,3}\b/g, (address) => {
        if (!address.split('.').every((octet) => Number(octet) <= 255)) return address;
        count += 1;
        return '[IP СКРЫТ]';
      });
      value = value.replace(/(^|[^\d+])((?:\+7|8)(?:[\s().-]*\d){10})(?!\d)/g, (_, before) => {
        count += 1;
        return before + '[ТЕЛЕФОН СКРЫТ]';
      });
      value = value.replace(/(^|[^\d])((?:\d{4}[ -]){3}\d{4}|\d{16})(?!\d)/g, (_, before) => {
        count += 1;
        return before + '[КАРТА СКРЫТА]';
      });
      $('redact-output').textContent = value || 'Добавьте текст слева, чтобы увидеть результат.';
      if ($('redact-count')) $('redact-count').textContent = 'Замен: ' + count;
      if (redactInput.value.trim()) toast(count ? 'Обезличено фрагментов: ' + count : 'Поддерживаемые шаблоны не обнаружены');
      else toast('Добавьте текст для обезличивания');
    }
    $('redact-button')?.addEventListener('click', redact);
    $('redact-reset')?.addEventListener('click', () => {
      if (redactInput) redactInput.value = '';
      if ($('redact-output')) $('redact-output').textContent = 'Результат появится здесь';
      if ($('redact-count')) $('redact-count').textContent = 'Замен: 0';
      redactInput?.focus();
    });

    const auditItems = [
      { name: 'mfa', points: 25, advice: 'Включите двухфакторную аутентификацию для почты и важных аккаунтов.' },
      { name: 'manager', points: 20, advice: 'Храните уникальные пароли в менеджере паролей.' },
      { name: 'backup', points: 20, advice: 'Настройте резервные копии и проверьте восстановление файлов.' },
      { name: 'updates', points: 20, advice: 'Включите автоматические обновления системы, браузера и приложений.' },
      { name: 'access', points: 15, advice: 'Проверьте разрешения приложений и удалите лишний доступ к данным.' }
    ];
    function updateAudit() {
      const form = $('audit-form');
      if (!form) return;
      let score = 0;
      const pending = [];
      auditItems.forEach((item) => {
        const input = form.querySelector('[name="' + item.name + '"]');
        if (input?.checked) score += item.points;
        else pending.push(item.advice);
      });
      if ($('audit-score')) $('audit-score').textContent = String(score);
      const progress = $('audit-progress');
      if (progress) {
        const radius = Number(progress.getAttribute('r')) || 50;
        const circumference = 2 * Math.PI * radius;
        progress.style.strokeDasharray = String(circumference);
        progress.style.strokeDashoffset = String(circumference * (1 - score / 100));
        progress.setAttribute('aria-valuenow', String(score));
      }
      if ($('audit-message')) {
        $('audit-message').textContent = score === 100 ? 'Отличная база цифровой гигиены' : score >= 70 ? 'Хорошая база. Усилим слабые места' : score >= 40 ? 'Есть основа. Добавьте несколько привычек' : 'Начните с самых важных шагов';
      }
      const recommendations = $('audit-recommendations');
      if (recommendations) {
        recommendations.replaceChildren();
        (pending.length ? pending : ['Регулярно пересматривайте настройки. Этот чек-лист помогает оценить привычки и не заменяет профессиональный аудит.']).forEach((advice) => {
          const li = document.createElement('li');
          li.textContent = advice;
          recommendations.appendChild(li);
        });
      }
    }
    $('audit-form')?.addEventListener('change', updateAudit);
    $('audit-form')?.addEventListener('submit', (event) => {
      event.preventDefault();
      updateAudit();
    });
    updateAudit();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', ready, { once: true });
  else ready();
}());
