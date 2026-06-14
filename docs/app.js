const menuButton = document.querySelector(".menu-button");
const nav = document.querySelector("nav");
const startButton = document.querySelector("#startButton");
const startPanel = document.querySelector("#startPanel");
const copyButton = document.querySelector(".copy-button");
const clock = document.querySelector("#clock");

menuButton?.addEventListener("click", () => {
  const open = menuButton.getAttribute("aria-expanded") !== "true";
  menuButton.setAttribute("aria-expanded", String(open));
  nav.classList.toggle("open", open);
});

nav?.addEventListener("click", (event) => {
  if (event.target.closest("a")) {
    nav.classList.remove("open");
    menuButton?.setAttribute("aria-expanded", "false");
  }
});

startButton?.addEventListener("click", () => {
  const open = !startPanel.classList.contains("open");
  startPanel.classList.toggle("open", open);
  startPanel.setAttribute("aria-hidden", String(!open));
  startButton.setAttribute("aria-expanded", String(open));
});

copyButton?.addEventListener("click", async () => {
  try {
    await navigator.clipboard.writeText(copyButton.dataset.copy);
    copyButton.textContent = "Copied";
    window.setTimeout(() => {
      copyButton.textContent = "Copy";
    }, 1600);
  } catch {
    copyButton.textContent = "Select command";
  }
});

if (clock) {
  const updateClock = () => {
    clock.textContent = new Intl.DateTimeFormat([], {
      hour: "2-digit",
      minute: "2-digit",
    }).format(new Date());
  };
  updateClock();
  window.setInterval(updateClock, 30000);
}
