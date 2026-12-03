// @hugocxl/design page behaviour, optional: the masthead hairline once the page has scrolled and
// the copy button of .ds-code blocks. Load with <script type="module" src=".../design.js">.
const masthead = document.querySelector('.ds-masthead');
if (masthead) {
  const mark = () => masthead.toggleAttribute('data-scrolled', scrollY > 0);
  mark();
  addEventListener('scroll', mark, { passive: true });
}

document.addEventListener('click', async event => {
  const button = event.target.closest?.('.ds-code button');
  if (!button) return;
  try {
    await navigator.clipboard.writeText(button.closest('.ds-code').querySelector('pre').textContent);
    button.textContent = 'Copied';
  } catch {
    button.textContent = 'Select to copy';
  }
  setTimeout(() => { button.textContent = 'Copy'; }, 1600);
});

