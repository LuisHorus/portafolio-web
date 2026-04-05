// ── Manejo seguro de errores en imágenes de preview (OWASP A05 — sin inline handlers) ──
document.querySelectorAll("img[data-preview]").forEach((img) => {
  img.addEventListener("error", function () {
    this.style.display = "none";
  });
});

// ── Dark / Light mode ─────────────────────────────────────────────────────────
const btnTema = document.getElementById("btn-tema");
const body    = document.body;

// Recordar preferencia del usuario
if (localStorage.getItem("tema") === "light") {
  body.classList.add("light");
  btnTema.textContent = "☀️";
} else {
  btnTema.textContent = "🌙";
}

btnTema.addEventListener("click", () => {
  const esLight = body.classList.toggle("light");
  btnTema.textContent = esLight ? "☀️" : "🌙";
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

// ── Fade-in al hacer scroll ────────────────────────────────────────────────────
const style = document.createElement("style");
style.textContent = `.visible { opacity: 1 !important; transform: translateY(0) !important; }`;
document.head.appendChild(style);

const observer = new IntersectionObserver(
  (entries) => entries.forEach((e) => { if (e.isIntersecting) e.target.classList.add("visible"); }),
  { threshold: 0.1 }
);

document.querySelectorAll(
  ".skill-card, .timeline-item, .logros-card, .edu-card, .stat-card"
).forEach((el) => {
  el.style.opacity    = "0";
  el.style.transform  = "translateY(18px)";
  el.style.transition = "opacity 0.45s ease, transform 0.45s ease";
  observer.observe(el);
});
