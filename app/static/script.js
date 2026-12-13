const builder = document.querySelector("#pizza-builder");
const total = builder.querySelector("#pizza-total");
const formatPrice = new Intl.NumberFormat("es-AR");

function updateTotal() {
  const size = builder.querySelector('input[name="size"]:checked');
  const ingredients = builder.querySelectorAll('input[name="ingredient"]:checked');
  let price = Number(size.dataset.price);

  for (const ingredient of ingredients) {
    price += Number(ingredient.dataset.price);
  }

  total.value = `$ ${formatPrice.format(price)}`;
}

builder.addEventListener("change", updateTotal);
window.addEventListener("pageshow", updateTotal);
updateTotal();
