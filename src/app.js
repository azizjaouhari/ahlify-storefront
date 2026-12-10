/* Ahlify site: the phone-width menu and the demo form (opens WhatsApp or email with the details filled in). */
(() => {
  const btn = document.querySelector(".navbtn"), nav = document.getElementById("nav");
  const close = () => { nav.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); };
  btn?.addEventListener("click", () => { const open = nav.classList.toggle("open"); btn.setAttribute("aria-expanded", String(open)); });
  nav?.addEventListener("click", (e) => { if (e.target.closest("a")) close(); });
  document.addEventListener("keydown", (e) => { if (e.key === "Escape" && nav?.classList.contains("open")) { close(); btn.focus(); } });

  // GitHub Pages has no server, so the form hands the request to WhatsApp (or email). Nothing is stored here.
  const form = document.getElementById("demo-form");
  if (!form) return;
  const message = () => {
    const lines = [form.dataset.intro];
    form.querySelectorAll("label").forEach((l) => {
      const f = l.querySelector("input,select");
      if (f && f.value.trim()) lines.push(`${l.firstChild.textContent.trim()}: ${f.value.trim()}`);
    });
    return lines.join("\n");
  };
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    if (!form.reportValidity()) return;
    window.open(`${form.dataset.wa}?text=${encodeURIComponent(message())}`, "_blank", "noopener");
  });
  form.querySelector('[data-send="email"]')?.addEventListener("click", () => {
    if (!form.reportValidity()) return;
    window.location.href = `mailto:${form.dataset.email}?subject=${encodeURIComponent(form.dataset.intro)}&body=${encodeURIComponent(message())}`;
  });
})();
