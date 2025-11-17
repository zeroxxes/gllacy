// console.log("hello world");

const modalOpen = document.querySelector(".button-contacts");

if (modalOpen){

    const modal = document.querySelector(".modal");
    const modalClose = modal.querySelector(".modal-close");

    modalOpen.addEventListener('click', function () {
        modal.classList.remove('modal-hidden')
    })

    modalClose.addEventListener('click', function () {
        modal.classList.add('modal-hidden')

    })
}

const modalSearchOpen = document.querySelector(".header-button-search");
const modalSearch = document.querySelector(".modal-search");


modalSearchOpen.addEventListener('click', function () {
    // if (modalSearch.classList.contains("modal-hidden")) {
    //     modalSearch.classList.remove('modal-hidden')
    // } else {
    //     modalSearch.classList.add('modal-hidden')
    // }
    modalSearch.classList.toggle("modal-hidden");
})


const modalEnterOpen = document.querySelector(".header-button-enter");
const modalEnter = document.querySelector(".modal-enter");


modalEnterOpen.addEventListener('click', function () {
    modalEnter.classList.toggle("modal-hidden");
})


const modalCartOpen = document.querySelector(".header-button-cart");
const modalCart = document.querySelector(".modal-cart");


modalCartOpen.addEventListener('click', function () {
    modalCart.classList.toggle("modal-hidden");
})


// const toggle1 = document.getElementById("toggle1")
// const toggle2 = document.getElementById("toggle2")
// const toggle3 = document.getElementById("toggle3")
// const slide1 = document.querySelector(".slide1");
// const slide2 = document.querySelector(".slide2");
// const slide3 = document.querySelector(".slide3");
// const body = document.querySelector("body")

// toggle1.addEventListener('click', function () {
//     toggle1.classList.add("slide-button-active")
//     toggle2.classList.remove("slide-button-active")
//     toggle3.classList.remove("slide-button-active")
//     slide1.classList.add("slide-active")
//     slide2.classList.remove("slide-active")
//     slide3.classList.remove("slide-active")
//     body.style.backgroundColor = "#849D8F"
// })

// toggle2.addEventListener('click', function () {
//     toggle1.classList.remove("slide-button-active")
//     toggle2.classList.add("slide-button-active")
//     toggle3.classList.remove("slide-button-active")
//     slide1.classList.remove("slide-active")
//     slide2.classList.add("slide-active")
//     slide3.classList.remove("slide-active")
//     body.style.backgroundColor = "#8996A6"
// })

// toggle3.addEventListener('click', function () {
//     toggle1.classList.remove("slide-button-active")
//     toggle2.classList.remove("slide-button-active")
//     toggle3.classList.add("slide-button-active")
//     slide1.classList.remove("slide-active")
//     slide2.classList.remove("slide-active")
//     slide3.classList.add("slide-active")
//     body.style.backgroundColor = "#9D8B84"
// })

const colors = ["#849D8F", "#8996A6", "#9D8B84"]

const body = document.querySelector("body")
const toggles = document.querySelectorAll(".slide-button")
const slides = document.querySelectorAll(".slide")

colors.forEach(function (color, index) {
        if (index === 2) {
            console.log(color)
        }
})



if (toggles){
    toggles.forEach(function (element, index) {
        element.addEventListener('click', function () {

            toggles.forEach(function (btn) {
                btn.classList.remove("slide-button-active")
            })
            toggles[index].classList.add("slide-button-active")

            slides.forEach(function (slide) {
                slide.classList.remove("slide-active")
            })
            slides[index].classList.add("slide-active")

            body.style.backgroundColor = colors[index]
        })
    })
}