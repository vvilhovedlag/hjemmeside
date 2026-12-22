async function initializeMenu() {
    const content = document.getElementById("content");
    const mainContent = document.getElementById("main-content");

    if (content && mainContent) {
        mainContent.appendChild(content);
        content.hidden = false;
    }

    const menuSlot = document.querySelector("[data-menu-slot]");
    if (!menuSlot) {
        document.body.classList.add("page-ready");
        return;
    }

    try {
        const response = await fetch("/partials/menu.html");
        if (!response.ok) {
            throw new Error(`Kunne ikke laste meny: ${response.status} ${response.statusText}`);
        }

        menuSlot.innerHTML = await response.text();
    } catch (error) {
        console.error(error);
        document.body.classList.add("page-ready");
        return;
    }

    const wideMenu = document.getElementById("wide-menu");
    if (!wideMenu) {
        document.body.classList.add("page-ready");
        return;
    }

    wideMenu.setAttribute("role", "navigation");
    wideMenu.setAttribute("aria-label", "Hovedmeny");

    const accordions = [...wideMenu.querySelectorAll(".accordion")];
    let openAccordion = null;

    function showOnlyAccordion(nextAccordion) {
        for (const accordion of accordions) {
            accordion.classList.remove("active");
            accordion.setAttribute("aria-expanded", "false");
            const panel = accordion.nextElementSibling;
            if (panel) {
                panel.hidden = true;
                panel.style.display = "none";
            }
        }

        openAccordion = nextAccordion;
        if (openAccordion) {
            openAccordion.classList.add("active");
            openAccordion.setAttribute("aria-expanded", "true");
            const panel = openAccordion.nextElementSibling;
            if (panel) {
                panel.hidden = false;
                panel.style.display = "block";
            }
        }
    }

    for (const accordion of accordions) {
        const panel = accordion.nextElementSibling;
        if (panel) {
            const panelId = `${accordion.id}-panel`;
            panel.id = panelId;
            accordion.setAttribute("aria-controls", panelId);
            accordion.setAttribute("aria-expanded", "false");
            panel.hidden = true;
        }

        accordion.addEventListener("click", () => {
            showOnlyAccordion(openAccordion === accordion ? null : accordion);
            sessionStorage.setItem("accordions", openAccordion?.id || "");
        });
    }

    const links = [...wideMenu.querySelectorAll("a")];
    const currentPath = window.location.pathname;
    let currentLink = null;

    for (const link of links) {
        const linkPath = new URL(link.href, window.location.href).pathname;
        if (linkPath === currentPath) {
            currentLink = link;
            break;
        }
    }

    if (currentLink) {
        currentLink.classList.add("chosen-page");
        currentLink.setAttribute("aria-current", "page");
        const chosenPanel = currentLink.closest(".panel");
        if (chosenPanel) {
            showOnlyAccordion(chosenPanel.previousElementSibling);
        }
    } else {
        const storedAccordion = document.getElementById(sessionStorage.getItem("accordions"));
        showOnlyAccordion(accordions.includes(storedAccordion) ? storedAccordion : null);
    }

    for (const link of links) {
        link.addEventListener("click", () => {
            const chosenPanel = link.closest(".panel");
            const accordion = chosenPanel?.previousElementSibling;
            if (accordion?.classList.contains("accordion")) {
                sessionStorage.setItem("accordions", accordion.id);
            }
        });
    }

    const menuToggle = document.getElementById("menu-toggle");
    menuToggle?.setAttribute("aria-controls", "wide-menu");
    menuToggle?.addEventListener("click", () => {
        const isOpen = wideMenu.classList.toggle("open");
        menuToggle.setAttribute("aria-expanded", isOpen ? "true" : "false");
        menuToggle.setAttribute("aria-label", isOpen ? "Lukk meny" : "Åpne meny");
    });

    for (const link of links) {
        link.addEventListener("click", () => {
            wideMenu.classList.remove("open");
            menuToggle?.setAttribute("aria-expanded", "false");
            menuToggle?.setAttribute("aria-label", "Åpne meny");
        });
    }

    document.body.classList.add("page-ready");
}

initializeMenu();
