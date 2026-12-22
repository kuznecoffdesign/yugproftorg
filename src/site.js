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
const selector = document.querySelector('.selector');
if (selector) {
  const controls = [...selector.querySelectorAll('.selector-button')];
  const panels = [...selector.querySelectorAll('.selector-panel')];
  selector.querySelector('.selector-controls').setAttribute('role','tablist');
  function select(index, focus = false) {
    controls.forEach((element, i) => {
      element.setAttribute('role','tab');
      element.setAttribute('aria-selected', String(i === index));
      element.tabIndex = i === index ? 0 : -1;
      panels[i].setAttribute('role','tabpanel');
      panels[i].hidden = i !== index;
    });
    if (focus) controls[index].focus();
  }
  controls.forEach((element, i) => {
    element.addEventListener('click', () => select(i));
    element.addEventListener('keydown', event => {
      const next = {ArrowDown:(i+1)%controls.length,ArrowRight:(i+1)%controls.length,ArrowUp:(i+controls.length-1)%controls.length,ArrowLeft:(i+controls.length-1)%controls.length,Home:0,End:controls.length-1}[event.key];
      if (next !== undefined) {event.preventDefault();select(next,true);}
    });
  });
  select(0);
}
function revealMaterial() {
  const item = document.getElementById(location.hash.slice(1));
  const group = item?.closest('.catalog-group');
  if (group) {
    group.open = true;
    item.scrollIntoView({block:'start'});
  }
}
window.addEventListener('hashchange', revealMaterial);
revealMaterial();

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
