let currentSlide = 1;

function nextSlide() {
    document.getElementById(`slide${currentSlide}`).classList.remove("active");
    currentSlide++;
    document.getElementById(`slide${currentSlide}`).classList.add("active");
}

function generatePlan() {
    nextSlide();
}
