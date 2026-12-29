const modal = document.getElementById("problemModal");
const toast = document.getElementById("toast");
const form = document.getElementById("problemForm");

function showToast(message) {
  toast.textContent = message;
  toast.classList.add("show");
  window.setTimeout(() => toast.classList.remove("show"), 2800);
}
function openModal() {
  modal.classList.add("open");
  modal.setAttribute("aria-hidden", "false");
  document.getElementById("problemTitle").focus();
}
function closeModal() {
  modal.classList.remove("open");
  modal.setAttribute("aria-hidden", "true");
}
document.querySelectorAll("[data-open-modal]").forEach(button => button.addEventListener("click", openModal));
document.getElementById("closeModal").addEventListener("click", closeModal);
modal.addEventListener("click", event => { if (event.target === modal) closeModal(); });
document.addEventListener("keydown", event => { if (event.key === "Escape") closeModal(); });

document.querySelectorAll(".filter-tab").forEach(tab => {
  tab.addEventListener("click", () => {
    document.querySelectorAll(".filter-tab").forEach(item => item.classList.remove("selected"));
    tab.classList.add("selected");
    const filter = tab.dataset.filter;
    let visible = 0;
    document.querySelectorAll(".problem-card").forEach(card => {
      const show = filter === "all" || card.dataset.status === filter;
      card.hidden = !show;
      if (show) visible++;
    });
    document.getElementById("emptyState").hidden = visible !== 0;
  });
});

document.getElementById("mobileMenu").addEventListener("click", () => {
  document.getElementById("sidebar").classList.toggle("open");
});

form.addEventListener("submit", event => {
  event.preventDefault();
  const data = new FormData(form);
  const title = String(data.get("title")).trim();
  const description = String(data.get("description")).trim();
  if (!title || !description) return;

  // Front-end demonstration only: this does not save to a database.
  const card = document.createElement("article");
  card.className = "problem-card";
  card.dataset.status = "new";
  const body = document.createElement("div");
  body.className = "problem-body";
  const meta = document.createElement("div");
  meta.className = "problem-meta";
  const category = document.createElement("span");
  category.className = "category";
  category.textContent = String(data.get("category")).toUpperCase();
  const status = document.createElement("span");
  status.className = "status status-new";
  status.textContent = "● New";
  meta.append(category, status);
  const heading = document.createElement("h3");
  heading.textContent = title;
  const paragraph = document.createElement("p");
  paragraph.textContent = description;
  const footer = document.createElement("div");
  footer.className = "problem-footer";
  footer.textContent = "♧ 1 supporter     ◷ Just now     Reported by You";
  body.append(meta, heading, paragraph, footer);
  const symbol = document.createElement("div");
  symbol.className = "problem-symbol symbol-green";
  symbol.textContent = "✳";
  card.append(symbol, body);
  document.getElementById("problemList").prepend(card);
  card.scrollIntoView({ behavior: "smooth", block: "center" });
  form.reset();
  closeModal();
  document.querySelector('[data-filter="all"]').click();
  showToast("Demo problem added to this page. It is not saved yet.");
});
