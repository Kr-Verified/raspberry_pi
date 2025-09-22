const onbtn = document.getElementById("on");
const offbtn = document.getElementById("off");
const img = document.getElementById("img");
const imgs = ["light/static/off.png", "light/static/on.png"];

onbtn.addEventListener("click", () => {
    img.src = imgs[1];
    location.href = "https://10.150.1231/on";
});

offbtn.addEventListener("click", () => {
    img.src = imgs[0];
    location.href = "https://10.150.1231/off";
});