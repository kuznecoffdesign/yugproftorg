const header = document.querySelector('header');
const menu = document.getElementById('menu');
menu.addEventListener('click', () => {
  const open = header.classList.toggle('open');
  menu.setAttribute('aria-expanded', String(open));
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && header.classList.contains('open')) {
    header.classList.remove('open');
    menu.setAttribute('aria-expanded', 'false');
    menu.focus();
  }
});
// Both the inline form and enquiry dialog prepare an email draft locally.
function bindRequestForm(form) {
  const category = form.elements.category;
  const feedback = form.querySelector('[data-form-feedback]');
  const fileLabel = form.querySelector('[data-file-name]');
  const fileField = form.elements.estimate;
  const consentField = form.elements.personal_consent;
  fileField.addEventListener('change', () => {
    const file = fileField.files[0];
    fileLabel.hidden = !file;
    fileLabel.textContent = file ? 'Выбран файл: '+ file.name : '';
  });
  form.addEventListener('submit', event => {
    event.preventDefault();
    if (!consentField.checked) {
      feedback.textContent = 'Для подготовки заявки отметьте согласие на обработку персональных данных.';
      feedback.hidden = false;
      consentField.focus();
      return;
    }
    const name = form.elements.name.value.trim();
    const phone = form.elements.phone.value.trim();
    const comment = form.elements.comment.value.trim();
    if (!name || phone.replace(/\D/g,'').length < 7) {
      feedback.textContent = 'Укажите имя и корректный номер телефона.';
      feedback.hidden = false;
      (!name ? form.elements.name : form.elements.phone).focus();
      return;
    }
    const selectedFile = fileField.files[0];
    const subject = 'Заявка на расчёт' + (category.value ? ' — '+category.value : '');
    const lines = ['Здравствуйте! Прошу рассчитать поставку.', '', 'Имя: '+name, 'Телефон: '+phone];
    if (category.value) lines.push('Направление: '+category.value);
    if (comment) lines.push('Комментарий: '+comment);
    if (selectedFile) lines.push('Смета: '+selectedFile.name+' (файл необходимо приложить к письму).');
    lines.push('', 'Согласие на обработку персональных данных: отмечено в форме.', 'Редакция согласия: 21.12.2026.', 'Время подтверждения (UTC): '+new Date().toISOString(), 'Страница обращения: '+location.pathname);
    const href = 'mailto:snab@ugproftorg.ru?subject='+encodeURIComponent(subject)+'&body='+encodeURIComponent(lines.join('\n'));
    feedback.textContent = 'Письмо подготовлено. Проверьте его в почтовом приложении, приложите смету при необходимости и нажмите «Отправить».';
    feedback.hidden = false;
    window.location.href = href;
  });
}
document.querySelectorAll('.request-form').forEach(bindRequestForm);
const requestDialog = document.getElementById('request-dialog');
if (requestDialog && typeof requestDialog.showModal === 'function') {
  const requestForm = document.getElementById('request-form');
  let previousTrigger;
  document.querySelectorAll('a[href="#request"]').forEach(trigger => {
    trigger.setAttribute('aria-haspopup','dialog');
    trigger.addEventListener('click', event => {
      event.preventDefault();
      previousTrigger = trigger;
      requestForm.elements.category.value = trigger.dataset.request || '';
      requestForm.elements.personal_consent.checked = false;
      requestForm.querySelector('[data-form-feedback]').hidden = true;
      requestDialog.showModal();
      requestForm.elements.name.focus({preventScroll:true});
    });
  });
  requestDialog.querySelector('.dialog-close').addEventListener('click', () => requestDialog.close());
  requestDialog.addEventListener('click', event => {
    if (event.target === requestDialog) {
      const rect = requestDialog.getBoundingClientRect();
      if (event.clientX < rect.left || event.clientX > rect.right || event.clientY < rect.top || event.clientY > rect.bottom) requestDialog.close();
    }
  });
  requestDialog.addEventListener('close', () => previousTrigger?.focus({preventScroll:true}));
}

const quickContact = document.getElementById('header-contact');
if (quickContact) {
  document.addEventListener('click', event => {
    if (quickContact.open && !quickContact.contains(event.target)) quickContact.open = false;
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && quickContact.open) {
      quickContact.open = false;
      quickContact.querySelector('summary').focus();
    }
  });
  quickContact.addEventListener('toggle', () => {
    if (quickContact.open && header.classList.contains('open')) {
      header.classList.remove('open');
      menu.setAttribute('aria-expanded','false');
    }
  });
}
const brandPause = document.querySelector('.brand-pause');
if (brandPause) {
  brandPause.addEventListener('click', () => {
    const paused = document.querySelector('.brand-marquee').classList.toggle('paused');
    brandPause.setAttribute('aria-pressed', String(paused));
    brandPause.setAttribute('aria-label', paused ? 'Продолжить движение логотипов' : 'Приостановить движение логотипов');
    brandPause.querySelector('span').textContent = paused ? '▶' : 'Ⅱ';
  });
}

// Reveal each visual unit once, without affecting users who prefer less motion.
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const selector = '.hero .split>div, .section-head, .facts>div, .catalog-card, .catalog-detail-card, .catalog-bottom, .feature-layout>img, .feature-copy, .benefit-grid article, .market-heading, .market-numbers article, .market-bottom, .steps article, .condition-intro, .condition-item, .condition-photo, .faq-intro, .faq-card, .inline-intro, .inline-form, .inline-direct, .format-grid article, .practical-intro, .practical-row, .compare-card, .work-copy, .bundle-visual, .set-grid article, .shipment-grid article, .receipt-flow article, .delivery-regions>div, .inner-hero>*, .scope-layout>*, .audience-list article, .first-order>div, .compact-cta';
  const observer = new IntersectionObserver(entries => {
    entries.forEach(entry => {
      if (entry.isIntersecting) {
        entry.target.classList.add('is-visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.06, rootMargin: '0px 0px -14px 0px' });
  const targets = [...document.querySelectorAll(selector)];
  targets.forEach(el => {
    if (el.closest('.reveal-item')) return;
    if (el.getBoundingClientRect().top < innerHeight) return;
    el.classList.add('reveal-item');
    observer.observe(el);
  });
  document.addEventListener('focusin', e => {
    const target = e.target.closest('.reveal-item');
    if (target) {target.classList.add('is-visible'); observer.unobserve(target);}
  });
}

// Keep the range intact; only the 20+ metric counts up. Both start
// independently when their own card is visible, and reduced motion stays static.
if ('IntersectionObserver' in window && !matchMedia('(prefers-reduced-motion: reduce)').matches) {
  const count = document.querySelector('[data-count="20"]');
  const range = document.querySelector('.market-range');
  if (count) {
    const numberCard = count.closest('article');
    const observer = new IntersectionObserver(entries => {
      if (!entries.some(entry => entry.isIntersecting)) return;
      observer.disconnect();
      numberCard.classList.add('metric-counting');
      count.textContent = '0';
      const started = performance.now();
      const duration = 1250;
      function frame(now) {
        const progress = Math.min(1, (now - started) / duration);
        const eased = 1 - Math.pow(1 - progress, 2);
        count.textContent = String(Math.floor(20 * eased));
        if (progress < 1) requestAnimationFrame(frame);
        else { count.textContent = '20'; numberCard.classList.remove('metric-counting'); }
      }
      requestAnimationFrame(frame);
    }, {threshold:.28});
    observer.observe(numberCard);
  }
  if (range) {
    const observer = new IntersectionObserver(entries => {
      if (!entries.some(entry => entry.isIntersecting)) return;
      observer.disconnect();
      range.classList.add('range-enter');
    }, {threshold:.28});
    observer.observe(range.closest('article'));
  }
}

// A quote request calculator: never assumes a supplier price. The optional
// visitor-entered unit rate calculates the material subtotal only.
const calc = document.getElementById('quick-calc-form');
if (calc) {
  const f = calc.elements;
  const total = document.getElementById('calc-total');
  const note = document.getElementById('calc-note');
  const rub = new Intl.NumberFormat('ru-RU', {style:'currency',currency:'RUB',maximumFractionDigits:2});
  const getSubtotal = () => {
    const quantity = f.quantity.valueAsNumber, price = f.price.valueAsNumber;
    if (!f.quantity.validity.valid || !f.price.validity.valid || !Number.isFinite(quantity) || !Number.isFinite(price) || quantity <= 0 || price <= 0) return null;
    return quantity * price;
  };
  const update = () => {
    const sum = getSubtotal();
    total.textContent = sum === null ? 'По запросу' : rub.format(sum);
    note.textContent = sum === null ? 'Цена зависит от марки, объёма и наличия. Доставка рассчитывается отдельно.' : 'По введённой вами цене, без доставки. Не является предложением поставщика.';
  };
  calc.addEventListener('input',update);
  calc.querySelector('.calc-price-detail').addEventListener('toggle',event => {
    if (!event.target.open) { f.price.value=''; update(); }
  });
  document.querySelectorAll('[data-calc-material]').forEach(link => link.addEventListener('click', () => {
    f.material.value = link.dataset.calcMaterial;
    update();
  }));
  calc.addEventListener('submit', event => {
    event.preventDefault();
    if (!calc.reportValidity()) return;
    const sum = getSubtotal();
    const lines = [
      'Материал: '+f.material.value.trim(),
      'Количество: '+f.quantity.value+' '+f.unit.value,
      'Город доставки: '+f.city.value.trim()
    ];
    if (sum !== null) lines.push('Ориентир цены пользователя: '+rub.format(f.price.valueAsNumber)+' / '+f.unit.value,'Сумма материалов по введённой цене: '+rub.format(sum)+' (без доставки)');
    const form = requestDialog && typeof requestDialog.showModal === 'function' ? document.getElementById('request-form') : document.getElementById('inline-request-form');
    if (!form) return;
    form.elements.category.value = 'Быстрый расчёт закупки';
    form.elements.comment.value = lines.join('\n');
    form.elements.personal_consent.checked = false;
    form.querySelector('[data-form-feedback]').hidden = true;
    if (requestDialog && typeof requestDialog.showModal === 'function') {
      requestDialog.showModal();
      form.elements.name.focus({preventScroll:true});
    } else {
      form.scrollIntoView({block:'start'});
      form.elements.name.focus();
    }
  });
  if (requestDialog) requestDialog.addEventListener('close', () => {
    if (document.getElementById('request-form').elements.category.value === 'Быстрый расчёт закупки') calc.querySelector('.calc-submit').focus({preventScroll:true});
  });
  update();
}
