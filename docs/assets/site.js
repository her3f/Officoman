"use strict";

const isArabic = document.documentElement.lang === "ar";
const isRtl = document.documentElement.dir === "rtl";

const header = document.querySelector("header.site");
const menu = document.querySelector(".menu-toggle");
if (header && menu) {
  header.classList.add("js-menu");
  menu.hidden = false;
  const closeMenu = () => {
    header.classList.remove("menu-open");
    menu.setAttribute("aria-expanded", "false");
  };
  menu.addEventListener("click", () => {
    const expanded = menu.getAttribute("aria-expanded") !== "true";
    menu.setAttribute("aria-expanded", String(expanded));
    header.classList.toggle("menu-open", expanded);
  });
  header.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && menu.getAttribute("aria-expanded") === "true") {
      closeMenu();
      menu.focus();
    }
  });
  header.querySelectorAll("nav a").forEach((link) => link.addEventListener("click", closeMenu));
  const closeOutside = (event) => {
    if (!header.contains(event.target)) closeMenu();
  };
  document.addEventListener("pointerdown", closeOutside);
  document.addEventListener("focusin", closeOutside);
  window.matchMedia("(max-width: 820px)").addEventListener("change", closeMenu);

  // Keep the same section when switching languages, including a selected download.
  const language = header.querySelector(".language-switch");
  const links = Array.from(header.querySelectorAll(".main-links a"));
  const current = links.find((link) => link.hasAttribute("aria-current"));
  const syncSection = () => {
    const hash = window.location.hash;
    const target = hash && document.getElementById(hash.slice(1));
    language.hash = target ? hash : "";
    const active = target && links.find((link) => link.hash === hash);
    links.forEach((link) => link.removeAttribute("aria-current"));
    if (active) active.setAttribute("aria-current", "location");
    else if (current) current.setAttribute("aria-current", "page");
  };
  window.addEventListener("hashchange", syncSection);
  syncSection();
}

const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
function selectTab(tab) {
  tabs.forEach((item) => {
    const selected = item === tab;
    item.setAttribute("aria-selected", String(selected));
    item.tabIndex = selected ? 0 : -1;
    document.getElementById(item.getAttribute("aria-controls")).hidden = !selected;
  });
}
tabs.forEach((tab, index) => {
  tab.addEventListener("click", () => selectTab(tab));
  tab.addEventListener("keydown", (event) => {
    let next;
    const step = isRtl ? -1 : 1;
    if (event.key === "ArrowRight") next = (index + step + tabs.length) % tabs.length;
    if (event.key === "ArrowLeft") next = (index - step + tabs.length) % tabs.length;
    if (event.key === "Home") next = 0;
    if (event.key === "End") next = tabs.length - 1;
    if (next !== undefined) {
      event.preventDefault();
      selectTab(tabs[next]);
      tabs[next].focus();
    }
  });
});

const filters = document.querySelector(".platform-filter");
if (filters) {
  filters.hidden = false;
  const names = isArabic
    ? { all: "جميع الأنظمة", windows: "Windows x64", macos: "macOS · أجهزة Apple silicon وIntel", linux: "Linux x86_64" }
    : { all: "All platforms", windows: "Windows x64", macos: "macOS · Apple silicon + Intel", linux: "Linux x86_64" };
  filters.querySelectorAll("button").forEach((button) => {
    button.addEventListener("click", () => {
      const platform = button.dataset.os;
      filters.querySelectorAll("button").forEach((item) => item.setAttribute("aria-pressed", String(item === button)));
      document.querySelectorAll("[data-platform]").forEach((cell) => {
        cell.hidden = platform !== "all" && cell.dataset.platform !== platform;
      });
      document.querySelector(".downloads").classList.toggle("filtered", platform !== "all");
      document.getElementById("download-status").textContent = isArabic
        ? `عرض التنزيلات: ${names[platform]}`
        : `Showing downloads for ${names[platform]}`;
    });
  });
}
