const button = document.querySelector('.burger');
const navigation = document.querySelector('nav.main');

if (button && navigation) {
  function setMenu(open) {
    navigation.classList.toggle('open', open);
    button.setAttribute('aria-expanded', String(open));
  }

  button.addEventListener('click', () => setMenu(!navigation.classList.contains('open')));
  navigation.addEventListener('click', event => {
    if (event.target.closest('a')) setMenu(false);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && navigation.classList.contains('open')) {
      setMenu(false);
      button.focus();
    }
  });
}
