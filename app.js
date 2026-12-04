(() => {
  'use strict';

  const $ = (selector, root = document) => root.querySelector(selector);
  const $$ = (selector, root = document) => [...root.querySelectorAll(selector)];
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)');
  let toastTimer;

  window.vitalisToast = (message) => {
    const toast = $('#toast');
    if (!toast) return;
    clearTimeout(toastTimer);
    toast.textContent = message;
    toast.classList.add('show');
    toastTimer = setTimeout(() => toast.classList.remove('show'), 3800);
  };

  function saveText(filename, content) {
    const blob = new Blob(['\uFEFF', content], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = filename;
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1500);
  }

  const menuToggle = $('#menu-toggle');
  const nav = $('#main-nav');
  function closeMenu() {
    menuToggle?.setAttribute('aria-expanded', 'false');
    nav?.classList.remove('open');
  }
  menuToggle?.addEventListener('click', () => {
    const open = menuToggle.getAttribute('aria-expanded') !== 'true';
    menuToggle.setAttribute('aria-expanded', String(open));
    nav?.classList.toggle('open', open);
  });
  $$('a', nav || document.createElement('nav')).forEach(link => link.addEventListener('click', closeMenu));
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape') closeMenu();
  });

  const navLinks = $$('#main-nav a[href^="#"]');
  const sections = navLinks.map(link => $(link.getAttribute('href'))).filter(Boolean);
  if ('IntersectionObserver' in window) {
    const sectionObserver = new IntersectionObserver(entries => {
      const visible = entries.filter(entry => entry.isIntersecting).sort((a, b) => b.intersectionRatio - a.intersectionRatio)[0];
      if (!visible) return;
      navLinks.forEach(link => {
        const active = link.getAttribute('href') === '#' + visible.target.id;
        link.classList.toggle('current', active);
        if (active) link.setAttribute('aria-current', 'location');
        else link.removeAttribute('aria-current');
      });
    }, { rootMargin: '-15% 0px -55% 0px', threshold: [0, 0.2, 0.5] });
    sections.forEach(section => sectionObserver.observe(section));
    const revealObserver = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('visible', 'is-visible');
        revealObserver.unobserve(entry.target);
      });
    }, { threshold: 0.07 });
    $$('.reveal').forEach(element => revealObserver.observe(element));
  } else {
    $$('.reveal').forEach(element => element.classList.add('visible', 'is-visible'));
  }
  $('#back-top')?.addEventListener('click', () => window.scrollTo({ top: 0, behavior: reducedMotion.matches ? 'instant' : 'smooth' }));

  const scenarios = {
    phishing: {
      title: 'Фишинговая ссылка',
      description: 'Письмо от «службы поддержки» ведёт на поддельную страницу входа. Посмотрите, как меняется оценка риска.',
      steps: [
        { time: '09:41:02', title: 'Подозрительное письмо', detail: 'В учебном почтовом шлюзе обнаружен адрес отправителя вне доверенного домена.', tag: 'Анализ', type: 'info', risk: 42 },
        { time: '09:41:03', title: 'Подмена страницы входа', detail: 'Домен страницы отличается от корпоративного. Сценарий помечен как фишинг.', tag: 'Высокий риск', type: 'warning', risk: 86 },
        { time: '09:41:04', title: 'Переход заблокирован', detail: 'В симуляции ссылка изолирована, пользователю показано предупреждение.', tag: 'Заблокировано', type: 'success', risk: 8 }
      ]
    },
    export: {
      title: 'Массовая выгрузка данных',
      description: 'Учётная запись запрашивает необычно большой объём файлов. Система сопоставляет активность с политикой доступа.',
      steps: [
        { time: '14:23:10', title: 'Необычный объём выгрузки', detail: 'Тестовый пользователь запросил 240 файлов за короткий интервал.', tag: 'Аномалия', type: 'info', risk: 54 },
        { time: '14:23:11', title: 'Нарушение политики доступа', detail: 'В наборе найдены документы с меткой «Конфиденциально».', tag: 'Высокий риск', type: 'warning', risk: 91 },
        { time: '14:23:12', title: 'Выгрузка приостановлена', detail: 'Учебное правило остановило передачу и создало событие для проверки.', tag: 'Остановлено', type: 'success', risk: 12 }
      ]
    },
    login: {
      title: 'Подозрительный вход',
      description: 'Вход с нового устройства не совпадает с привычным контекстом пользователя. Включается дополнительная проверка.',
      steps: [
        { time: '02:17:31', title: 'Новое устройство', detail: 'В тестовой среде зафиксирована попытка входа с неизвестного браузера.', tag: 'Проверка', type: 'info', risk: 38 },
        { time: '02:17:32', title: 'Контекст входа изменился', detail: 'Время и устройство отличаются от заданного учебного профиля.', tag: 'Требует проверки', type: 'warning', risk: 78 },
        { time: '02:17:33', title: 'Запрошен второй фактор', detail: 'В симуляции доступ закрыт до подтверждения личности пользователя.', tag: 'Доступ ограничен', type: 'success', risk: 10 }
      ]
    }
  };
  let scenarioKey = 'phishing';
  let simulationTimer;
  let runGeneration = 0;
  let scenarioRunning = false;
  let loggedEvents = [];
  const eventList = $('#event-list');
  const runButton = $('#run-scenario');
  const riskValue = $('#risk-value');
  const riskLabel = $('#risk-label');
  const demoState = $('#demo-state');
  demoState?.setAttribute('aria-live', 'polite');
  if (eventList) { eventList.setAttribute('aria-live', 'polite'); eventList.setAttribute('aria-relevant', 'additions'); }

  function updateRisk(value, state) {
    if (riskValue) {
      riskValue.textContent = String(value).padStart(2, '0');
      const card = riskValue.closest('.risk-card') || riskValue;
      card.dataset.state = state;
      card.style.setProperty('--risk', value);
      const circle = $('.risk-meter-progress');
      if (circle) circle.style.strokeDashoffset = String(314.159 * (1 - value / 100));
    }
    if (riskLabel) riskLabel.textContent = state === 'idle' ? 'Сценарий готов к запуску' : value >= 70 ? 'Высокий риск' : state === 'success' ? 'Угроза локализована' : 'Требует анализа';
  }
  function appendEvent(event) {
    if (!eventList) return;
    const row = document.createElement(['UL', 'OL'].includes(eventList.tagName) ? 'li' : 'div');
    row.className = 'event-row';
    const time = document.createElement('time');
    time.className = 'event-time';
    time.textContent = event.time;
    const indicator = document.createElement('span');
    indicator.className = 'event-indicator ' + event.type;
    indicator.setAttribute('aria-hidden', 'true');
    const content = document.createElement('div');
    content.className = 'event-content';
    const title = document.createElement('strong');
    title.textContent = event.title;
    const detail = document.createElement('span');
    detail.textContent = event.detail;
    content.append(title, detail);
    const tag = document.createElement('span');
    tag.className = 'event-tag ' + event.type;
    tag.textContent = event.tag;
    row.append(time, indicator, content, tag);
    eventList.append(row);
    loggedEvents.push(event);
  }
  function resetScenario() {
    clearTimeout(simulationTimer);
    runGeneration++;
    scenarioRunning = false;
    loggedEvents = [];
    eventList?.replaceChildren();
    const scenario = scenarios[scenarioKey];
    if ($('#scenario-title')) $('#scenario-title').textContent = scenario.title;
    if ($('#scenario-description')) $('#scenario-description').textContent = scenario.description;
    if (demoState) demoState.textContent = 'Ожидание сценария';
    if (runButton) { runButton.disabled = false; runButton.textContent = 'Запустить сценарий'; }
    $$('[data-scenario]').forEach(button => {
      const selected = button.dataset.scenario === scenarioKey;
      button.classList.toggle('active', selected);
      button.setAttribute('aria-pressed', String(selected));
    });
    updateRisk(0, 'idle');
    appendEvent({ time: '—', title: 'Демосреда готова', detail: 'Выберите сценарий и запустите учебную симуляцию. Реальные системы не проверяются.', tag: 'Учебные данные', type: 'info' });
    loggedEvents = [];
  }
  $$('[data-scenario]').forEach(button => button.addEventListener('click', () => {
    if (!scenarios[button.dataset.scenario]) return;
    scenarioKey = button.dataset.scenario;
    resetScenario();
  }));
  runButton?.addEventListener('click', () => {
    if (scenarioRunning) return;
    resetScenario();
    scenarioRunning = true;
    runButton.disabled = true;
    runButton.textContent = 'Симуляция выполняется';
    eventList?.replaceChildren();
    if (demoState) demoState.textContent = 'Учебная симуляция выполняется';
    const generation = runGeneration;
    const steps = scenarios[scenarioKey].steps;
    let index = 0;
    const tick = () => {
      if (generation !== runGeneration) return;
      const event = steps[index];
      appendEvent(event);
      updateRisk(event.risk, event.type === 'success' ? 'success' : 'warning');
      index++;
      if (index < steps.length) simulationTimer = setTimeout(tick, 1150);
      else {
        scenarioRunning = false;
        runButton.disabled = false;
        runButton.textContent = 'Повторить сценарий';
        if (demoState) demoState.textContent = 'Сценарий завершён';
        window.vitalisToast('Учебный сценарий завершён. Отчёт можно скачать.');
      }
    };
    simulationTimer = setTimeout(tick, 350);
  });
  $('#reset-scenario')?.addEventListener('click', resetScenario);
  $('#export-report')?.addEventListener('click', () => {
    const scenario = scenarios[scenarioKey];
    const lines = [
      'ВИТАЛИС ПРЕДИКТ — ОТЧЁТ УЧЕБНОЙ СИМУЛЯЦИИ',
      '', 'Этот отчёт содержит синтетические данные демонстрационного проекта.',
      'Он не является результатом проверки реальной инфраструктуры.',
      '', 'Сценарий: ' + scenario.title,
      'Статус: ' + (demoState?.textContent || 'Ожидание сценария'), '',
      ...loggedEvents.map(event => `${event.time} | ${event.title}\n${event.detail}\nРиск: ${event.risk}/100 · ${event.tag}\n`),
      ...(loggedEvents.length ? [] : ['Сценарий ещё не запускался. Событий нет.']),
      '', 'Данные и отчёт сформированы локально в браузере.'
    ];
    saveText('vitalis-predict-demo-report.txt', lines.join('\r\n'));
    window.vitalisToast('Отчёт учебной симуляции скачан');
  });
  if (eventList) resetScenario();

  function openDialog(dialog) {
    if (!dialog) return;
    closeMenu();
    if (typeof dialog.showModal === 'function') dialog.showModal();
    else dialog.setAttribute('open', '');
    dialog.scrollTop = 0;
  }
  function closeDialog(dialog) {
    if (!dialog) return;
    if (typeof dialog.close === 'function') dialog.close();
    else dialog.removeAttribute('open');
  }
  function addBackdropClose(dialog) {
    dialog?.addEventListener('click', event => {
      if (event.target !== dialog) return;
      const rect = dialog.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) closeDialog(dialog);
    });
  }
  const requestDialog = $('#request-dialog');
  const requestForm = $('#request-form');
  const formSuccess = $('#form-success');
  $$('[data-open-modal]').forEach(button => button.addEventListener('click', () => {
    if (requestForm) { requestForm.hidden = false; requestForm.reset(); }
    if (formSuccess) formSuccess.hidden = true;
    const interest = $('#request-interest');
    const topic = button.dataset.topic;
    if (interest && topic && [...interest.options].some(option => option.value === topic)) interest.value = topic;
    openDialog(requestDialog);
  }));
  $('#dialog-close')?.addEventListener('click', () => closeDialog(requestDialog));
  addBackdropClose(requestDialog);
  requestForm?.addEventListener('submit', event => {
    event.preventDefault();
    if (!requestForm.reportValidity()) return;
    const name = $('#request-name')?.value.trim() || 'Не указано';
    const email = $('#request-email')?.value.trim() || 'Не указано';
    const interest = $('#request-interest');
    const topic = interest?.selectedOptions?.[0]?.textContent || 'Общая информация';
    saveText('vitalis-predict-project-request.txt', [
      'Виталис Предикт — локальная заявка', '',
      'Имя: ' + name, 'Email: ' + email, 'Интерес: ' + topic, '',
      'Файл сформирован в браузере. Заявка никуда не отправлялась.',
      'Это демонстрационная форма учебного проекта о защите данных.'
    ].join('\r\n'));
    requestForm.hidden = true;
    if (formSuccess) {
      formSuccess.hidden = false;
      formSuccess.setAttribute('tabindex', '-1');
      formSuccess.focus();
    }
    window.vitalisToast('Заявка сохранена в файл на вашем устройстве');
  });

  const articles = {
    phishing: {
      title: 'Как распознать фишинг до первого клика',
      sections: [
        ['p', 'Фишинг — попытка выдать сообщение или сайт за доверенный источник, чтобы получить пароль, код подтверждения или платёжные данные. Проверка начинается ещё до перехода по ссылке.'],
        ['h3', 'Проверьте контекст'],
        ['ul', ['Вы ожидали это письмо или просьбу? Неожиданная срочность — повод остановиться.', 'Сверьте полный адрес отправителя. Имя в поле «От кого» легко скопировать.', 'Откройте нужный сервис через сохранённую закладку или введите адрес самостоятельно.']],
        ['h3', 'Не передавайте секреты'],
        ['p', 'Не сообщайте пароль и одноразовый код в ответ на письмо или звонок. Значок HTTPS говорит о защищённом соединении, но сам по себе не подтверждает честность сайта.'],
        ['h3', 'Если вы уже ввели пароль'],
        ['p', 'Перейдите в сервис известным вам способом, смените пароль, завершите незнакомые сеансы и включите многофакторную аутентификацию. Для рабочего аккаунта сообщите о событии ответственному за безопасность.']
      ]
    },
    zero: {
      title: 'Zero Trust: доверие нужно подтверждать',
      sections: [
        ['p', 'Zero Trust — подход к организации доступа, в котором расположение внутри корпоративной сети само по себе не означает доверие. Каждое обращение оценивается с учётом пользователя, устройства и запрашиваемого ресурса.'],
        ['h3', 'Три практических шага'],
        ['ul', ['Проверяйте личность и состояние устройства перед выдачей доступа.', 'Выдавайте только необходимые права и регулярно пересматривайте их.', 'Разделяйте ресурсы и учитывайте возможность компрометации отдельной учётной записи.']],
        ['h3', 'Начните с карты доступа'],
        ['p', 'Составьте список важных данных, определите владельцев и уточните, кому и для какой задачи нужен доступ. Затем добавляйте многофакторную аутентификацию, контроль устройств и журналирование.'],
        ['p', 'Это архитектурный подход, а не одна программа и не обещание полного отсутствия инцидентов. Настройки должны соответствовать задачам и рискам конкретной организации.']
      ]
    },
    backups: {
      title: 'Резервная копия, которую можно восстановить',
      sections: [
        ['p', 'Резервное копирование имеет смысл, когда данные удаётся вернуть в нужный момент. Автоматическая задача со статусом «Успешно» — только начало проверки.'],
        ['h3', 'Что предусмотреть'],
        ['ul', ['Храните несколько копий на независимых носителях или в независимых средах.', 'Отделите хотя бы одну копию от постоянного доступа основной системы.', 'Ограничьте права на удаление копий, включите шифрование и сохраните ключи восстановления отдельно.', 'Определите допустимую потерю данных по времени и срок восстановления.']],
        ['h3', 'Проводите учебное восстановление'],
        ['p', 'Выберите тестовый набор, восстановите его в отдельной среде, проверьте целостность и измерьте время. Запишите понятный порядок действий и убедитесь, что он доступен при недоступности основной системы.'],
        ['p', 'Периодичность копирования и проверок выбирают исходя из важности данных и скорости их изменения. Для рабочих систем план согласуют с ответственными специалистами.']
      ]
    }
  };
  const articleDialog = $('#article-dialog');
  $$('[data-open-article]').forEach(button => button.addEventListener('click', () => {
    const article = articles[button.dataset.openArticle];
    if (!article) return;
    if ($('#article-title')) $('#article-title').textContent = article.title;
    const body = $('#article-body');
    if (body) {
      body.replaceChildren();
      const covers = {
        phishing: ['workstation.jpg', 'Рабочее место с ноутбуком'],
        zero: ['office.jpg', 'Стеклянная архитектура офисного здания'],
        backups: ['abstract.jpg', 'Геометрические линии фасада здания']
      };
      const coverData = covers[button.dataset.openArticle];
      if (coverData) {
        const cover = document.createElement('img');
        cover.className = 'article-cover';
        cover.src = 'assets/' + coverData[0];
        cover.alt = coverData[1];
        cover.width = 900;
        cover.height = 480;
        body.append(cover);
      }
      article.sections.forEach(([tag, content]) => {
        const element = document.createElement(tag);
        if (Array.isArray(content)) content.forEach(text => { const item = document.createElement('li'); item.textContent = text; element.append(item); });
        else element.textContent = content;
        body.append(element);
      });
    }
    openDialog(articleDialog);
  }));
  $('#article-close')?.addEventListener('click', () => closeDialog(articleDialog));
  addBackdropClose(articleDialog);
})();
