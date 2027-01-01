
const menuButton = document.getElementById("menuButton");
const navigation = document.getElementById("navigation");

// MENU MOBILE
if (menuButton && navigation) {
    menuButton.addEventListener("click", () => {
        navigation.classList.toggle("open");
    });

    navigation.querySelectorAll("a").forEach(link => {
        link.addEventListener("click", () => {
            navigation.classList.remove("open");
        });
    });
}

// ANIMATION AU DEFILEMENT
const animatedSections = document.querySelectorAll(
    ".about, .vision, .domains, .contact"
);

if ("IntersectionObserver" in window) {
    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add("visible");
                observer.unobserve(entry.target);
            }
        });
    }, {
        threshold: 0.12
    });

    animatedSections.forEach(section => {
        section.classList.add("reveal");
        observer.observe(section);
    });
} else {
    animatedSections.forEach(section => {
        section.classList.add("visible");
    });
}
