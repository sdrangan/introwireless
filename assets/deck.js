// Shared by every deck: the header strip, live figures, equations and notes.
// Load after reveal.js, its notes plugin, KaTeX and KaTeX auto-render.
{
const CHAIN = ['Bits', 'Code', 'Modulate', 'Upconvert', 'Channel', 'Downconvert', 'Sync', 'Equalize', 'Decode'];
const lit = (document.body.dataset.block || '').split(' ');
const slides = [...document.querySelectorAll('.slides section')];

const strip = `<ul class="chain" aria-hidden="true">${CHAIN.map(c => `<li${lit.includes(c) ? ' class="on"' : ''}>${c}</li>`).join('')}</ul>`;
for (const slide of slides) slide.insertAdjacentHTML('afterbegin', strip);

// data-figure is the only place a figure and its settings are written.
for (const slide of slides) {
  const frame = slide.querySelector('iframe');
  if (frame && slide.dataset.figure) frame.src = slide.dataset.figure;
}

renderMathInElement(document.querySelector('.slides'));

const narrow = innerWidth < 700;
document.documentElement.classList.toggle('narrow', narrow);
Reveal.initialize({
  width: narrow ? 640 : 1280, height: narrow ? 1240 : 720, margin: .02, center: false,
  hash: true, slideNumber: 'c/t', transition: 'none', scrollActivationWidth: 0, plugins: [RevealNotes],
});

// The Notes button shows the current slide's notes under it.
const panel = document.createElement('div'), button = document.createElement('button');
panel.id = 'np'; panel.hidden = true;
button.id = 'nb'; button.type = 'button'; button.textContent = 'Notes';
button.setAttribute('aria-controls', 'np'); button.setAttribute('aria-expanded', 'false');
document.body.append(panel, button);
const show = () => { panel.innerHTML = Reveal.getCurrentSlide()?.querySelector('aside.notes')?.innerHTML || ''; };
Reveal.on('ready', show); Reveal.on('slidechanged', show);
button.onclick = () => {
  panel.hidden = !panel.hidden;
  button.textContent = panel.hidden ? 'Notes' : 'Hide notes';
  button.setAttribute('aria-expanded', String(!panel.hidden));
};

// <button data-open="slide-id" data-figure="fig.html?x=1"> opens a figure slide with other settings.
for (const b of document.querySelectorAll('button[data-open]')) b.onclick = () => {
  const target = document.getElementById(b.dataset.open);
  target.querySelector('iframe').src = b.dataset.figure;
  const at = Reveal.getIndices(target);
  Reveal.slide(at.h, at.v);
};
}
