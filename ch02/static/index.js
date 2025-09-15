const increaseBtn = document.getElementById('increase');
const submitBtn = document.getElementById('submit');
const num = document.getElementById('num');
let n = 0;

submitBtn.addEventListener('click', () => {
  location.href = 'https://10.150.2.10:5000/save' + n;
  n = 0;
  num.innerHTML = n;
});

increaseBtn.addEventListener('click', () => {
  n++;
  num.innerHTML = n;
});
