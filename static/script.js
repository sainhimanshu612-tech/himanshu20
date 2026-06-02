function scrollToBook() {
    document.getElementById("booking").scrollIntoView({
        behavior: "smooth"
    });
}

function bookNow() {
    let name = document.getElementById("name").value;
    let date = document.getElementById("date").value;

    alert("Booking Confirmed for " + name + " on " + date);
    return false;
}
function bookNow() {
    alert("Booking Submitted!");
    return true;  // 👈 important
}