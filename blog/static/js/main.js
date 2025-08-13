document.addEventListener('DOMContentLoaded', () => {
  // Efeito simples no header ao rolar
  const header = document.querySelector('.site-header');
  window.addEventListener('scroll', () => {
    header.style.boxShadow = window.scrollY > 10 ? '0 6px 24px rgba(0,0,0,.25)' : 'none';
  });
});
