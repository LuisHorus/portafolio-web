// Si la vista previa falla, se conserva la etiqueta de respaldo.
document.querySelectorAll("img[data-preview]").forEach((img) => {
  img.addEventListener("error", () => img.remove());
  if (img.complete && !img.naturalWidth) img.remove();
});

// ── Dark / Light mode ─────────────────────────────────────────────────────────
const btnTema = document.getElementById("btn-tema");
const body    = document.body;

// Recordar preferencia del usuario
if (localStorage.getItem("tema") === "light") {
  body.classList.add("light");
  btnTema.textContent = "☾";
} else {
  btnTema.textContent = "☼";
}

btnTema.addEventListener("click", () => {
  const esLight = body.classList.toggle("light");
  btnTema.textContent = esLight ? "☾" : "☼";
  localStorage.setItem("tema", esLight ? "light" : "dark");
});

// ── Filtro de proyectos ────────────────────────────────────────────────────────
document.querySelectorAll(".filtro-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    document.querySelectorAll(".filtro-btn").forEach((b) => b.classList.remove("activo"));
    btn.classList.add("activo");

    const filtro = btn.dataset.filtro;
    document.querySelectorAll(".proyecto-card").forEach((card) => {
      const mostrar = filtro === "todos" || card.dataset.tipo === filtro;
      card.classList.toggle("oculto", !mostrar);
    });
  });
});

// ── Nav activa según sección visible ──────────────────────────────────────────
const sections = document.querySelectorAll("section[id]");
const navLinks = document.querySelectorAll("nav ul li a");

window.addEventListener("scroll", () => {
  let current = "";
  sections.forEach((s) => {
    if (window.scrollY >= s.offsetTop - 100) current = s.id;
  });
  navLinks.forEach((a) => {
    a.classList.toggle("activo", a.getAttribute("href") === `#${current}`);
  });
});

const menu = document.getElementById("menu");
function toggleMenu(open) {
  menu.setAttribute("aria-expanded", String(open));
  menu.textContent = open ? "Cerrar" : "Menú";
}
menu.addEventListener("click", () => toggleMenu(menu.getAttribute("aria-expanded") !== "true"));
document.addEventListener("click", event => {
  if (!menu.contains(event.target)) toggleMenu(false);
});
document.addEventListener("keydown", event => {
  if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
    toggleMenu(false);
    menu.focus();
  }
});
