const $ = id => document.getElementById(id);
const PICKLES = [
  { match: /chicken|wing|bbq|barbecue|rib|brisket/i, name: 'Hot Honey Chips', brine: '#FFB52E', fruit: '#E8892B', rind: '#A34F12', shape: 'chip', chili: true, why: 'Sweet with a little heat, to cut the grease.', line: 'are sweet with a little heat, so they cut the grease' },
  { match: /cheese|charcuterie|board|ham|salad/i, name: 'Tiny Cornichons', brine: '#EAF29A', fruit: '#7FA83A', rind: '#466B1C', shape: 'whole', why: 'Small and tart, to wake up something creamy.', line: 'are small and tart, so they wake up something creamy' },
  { match: /taco|fish|shrimp|banh|sushi|rice/i, name: 'Lime Jalapeño Spears', brine: '#C9F07A', fruit: '#5FB548', rind: '#24702F', shape: 'spear', chili: true, why: 'Bright and spicy, for something light.', line: 'are bright and spicy, so they suit something light' },
  { match: /burger|beef|pastrami|sandwich|hot dog|reuben/i, name: 'Classic Dill Chips', brine: '#E3EE86', fruit: '#92B93B', rind: '#3F6B1E', shape: 'chip', why: 'Sharp and salty, to cut a rich beef patty.', line: 'are sharp and salty, so they cut a rich beef patty' },
];
const HOUSE = { ...PICKLES[3], name: 'Classic Dill Chips', why: 'Our safe first jar. It goes with most menus.', line: 'go with almost anything on a menu' };

function jar(p) {
  let fruit = '';
  if (p.shape === 'chip') for (let i = 0; i < 26; i++) {
    const x = 62 + (i % 4) * 68 + (Math.floor(i / 4) % 2) * 26 - 8, y = 482 - Math.floor(i / 4) * 54, r = (i * 47) % 50 - 25;
    fruit += `<g transform="translate(${x} ${y}) rotate(${r})"><ellipse rx="42" ry="33" fill="${p.rind}"/><ellipse rx="34" ry="26" fill="${p.fruit}"/><g fill="#fff" opacity=".5"><circle cx="-12" cy="-4" r="4"/><circle cx="3" cy="-10" r="4"/><circle cx="13" cy="3" r="4"/><circle cx="-2" cy="9" r="4"/></g></g>`;
  }
  if (p.shape === 'spear') for (let i = 0; i < 6; i++)
    fruit += `<g transform="translate(${54 + i * 45} ${330 + (i % 2) * 14}) rotate(${(i % 3 - 1) * 4})"><rect x="-24" y="-170" width="48" height="340" rx="24" fill="${p.rind}"/><rect x="-14" y="-160" width="28" height="320" rx="14" fill="${p.fruit}"/></g>`;
  if (p.shape === 'whole') for (let i = 0; i < 22; i++)
    fruit += `<g transform="translate(${64 + (i % 4) * 64} ${480 - Math.floor(i / 4) * 62}) rotate(${(i * 61) % 80 - 40})"><rect x="-46" y="-19" width="92" height="38" rx="19" fill="${p.rind}"/><rect x="-38" y="-15" width="70" height="14" rx="7" fill="${p.fruit}"/></g>`;
  const pepper = '<path d="M-14 -52C6 -58 20 -44 20 -22 20 14 4 44 -20 62 -12 34 -18 6 -22 -18 -24 -34 -24 -46 -14 -52Z" fill="#FF4F3A" stroke="#A3200F" stroke-width="5" stroke-linejoin="round"/><path d="M-4 -54C-4 -66 4 -74 14 -76" fill="none" stroke="#24702F" stroke-width="9" stroke-linecap="round"/>';
  const chili = p.chili ? `<g transform="translate(262 206) rotate(12)">${pepper}</g><g transform="translate(74 470) rotate(-28)">${pepper}</g>` : '';
  const [a, b, c] = p.name.split(' ');
  const words = c ? [a + ' ' + b, c] : [a, b];
  if (p.name === 'Hot Honey Chips') { words[0] = 'Hot Honey'; words[1] = 'Chips'; }
  return `<svg viewBox="0 0 330 540"><defs><clipPath id="glass"><path d="M46 96h238c24 14 34 34 34 62v322c0 28-18 46-46 46H58c-28 0-46-18-46-46V158c0-28 10-48 34-62z"/></clipPath></defs>
  <g clip-path="url(#glass)"><rect width="330" height="540" fill="#F7FBE0"/><rect y="124" width="330" height="420" fill="${p.brine}"/>${fruit}${chili}<rect x="26" y="150" width="16" height="330" rx="8" fill="#fff" opacity=".55"/></g>
  <path d="M46 96h238c24 14 34 34 34 62v322c0 28-18 46-46 46H58c-28 0-46-18-46-46V158c0-28 10-48 34-62z" fill="none" stroke="#123F2A" stroke-width="8"/>
  <rect x="34" y="12" width="262" height="84" rx="18" fill="#FF4F3A" stroke="#123F2A" stroke-width="8"/><path d="M78 30v48M122 30v48M166 30v48M210 30v48M254 30v48" stroke="#123F2A" stroke-width="6" opacity=".35" stroke-linecap="round"/>
  <g transform="rotate(-3 165 330)"><rect x="12" y="258" width="306" height="146" fill="#fff" stroke="#123F2A" stroke-width="8"/><text x="165" y="322" text-anchor="middle" font-family="Bagel" font-size="${words[0].length > 11 ? 38 : 50}" fill="#C42C19">${words[0]}</text><text x="165" y="376" text-anchor="middle" font-family="Bagel" font-size="50" fill="#123F2A">${words[1]}</text></g></svg>`;
}

function render(raw) {
  const dish = raw.trim().replace(/\s+/g, ' ').slice(0, 60);
  if (!dish) { $('hint').textContent = 'Type a dish, like “Fish tacos”.'; return false; }
  const found = PICKLES.find(p => p.match.test(dish)), p = found || HOUSE;
  const said = dish[0].toLowerCase() + dish.slice(1);
  $('hint').textContent = found ? '' : 'No match yet, so here is the house pick.';
  $('pick').textContent = p.name;
  $('why').textContent = p.why;
  $('body').textContent = `Hi! I saw the ${said} on your menu. Our ${p.name} ${p.line}. Can I drop off a free jar this week?`;
  $('jar').innerHTML = jar(p);
  $('copy').textContent = 'Copy the email';
  $('answer').classList.remove('old');
  return true;
}

function answer(dish) {
  if (!render(dish)) return;
  $('answer').classList.remove('pop'); void $('answer').offsetWidth; $('answer').classList.add('pop');
  if (innerWidth <= 1000) $('answer').scrollIntoView({ block: 'start' });
}

$('dish').addEventListener('input', () => $('answer').classList.add('old'));
$('form').addEventListener('submit', e => { e.preventDefault(); answer($('dish').value); });
document.querySelectorAll('.tries button').forEach(b => b.addEventListener('click', () => { $('dish').value = b.textContent; answer(b.textContent); }));
$('copy').addEventListener('click', async () => {
  try { await navigator.clipboard.writeText($('body').textContent); $('copy').textContent = 'Copied'; }
  catch { $('copy').textContent = 'Select the text to copy it'; }
});
render('Smash burger');
