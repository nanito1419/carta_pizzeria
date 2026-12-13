const { readFileSync } = require('node:fs');
const { join } = require('node:path');
const { runInNewContext } = require('node:vm');
const { test } = require('node:test');
const assert = require('node:assert/strict');

function mount() {
  const sizes = [8000, 10500, 13000, 15500].map((price, index) => ({ checked: index === 0, dataset: { price } }));
  const ingredients = [1200, 1600].map(price => ({ checked: false, dataset: { price } }));
  const total = { value: '' };
  const listeners = {};
  const menu = {
    querySelector: selector => selector === '#pizza-total' ? total : sizes.find(size => size.checked),
    querySelectorAll: () => ingredients.filter(ingredient => ingredient.checked),
    addEventListener: (name, callback) => { listeners[name] = callback; },
  };
  runInNewContext(readFileSync(join(__dirname, '../static/script.js'), 'utf8'), {
    document: { querySelector: () => menu },
    window: { addEventListener() {}, matchMedia: () => ({}) },
  });
  return { sizes, ingredients, total, change: () => listeners.change() };
}

const amount = value => new Intl.NumberFormat('es-AR').format(value);

test('each size sets the base price', () => {
  const { sizes, total, change } = mount();
  assert.equal(total.value, `$ ${amount(8000)}`);
  for (const [index, base] of [10500, 13000, 15500].entries()) {
    sizes[index].checked = false;
    sizes[index + 1].checked = true;
    change();
    assert.equal(total.value, `$ ${amount(base)}`);
  }
});

test('adding and removing ingredients updates the total without losing selections on size change', () => {
  const { sizes, ingredients, total, change } = mount();
  ingredients[0].checked = ingredients[1].checked = true;
  change();
  assert.equal(total.value, `$ ${amount(10800)}`);
  sizes[0].checked = false;
  sizes[1].checked = true;
  change();
  assert.equal(total.value, `$ ${amount(13300)}`);
  ingredients[0].checked = false;
  change();
  assert.equal(total.value, `$ ${amount(12100)}`);
  ingredients[1].checked = false;
  change();
  assert.equal(total.value, `$ ${amount(10500)}`);
});
