const button = document.getElementById("count");
let count = 0;

button.addEventListener("click", () => {
  count += 1;
  button.textContent = `Count: ${count}`;
});
