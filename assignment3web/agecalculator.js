function calculateAge() {
    let birthInput = document.getElementById("birthdate").value;

    if (!birthInput) {
        alert("Please select your birth date!");
        return;
    }

    let birthDate = new Date(birthInput);
    let today = new Date();

    if (birthDate > today) {
        alert("Birth date cannot be in the future!");
        return;
    }

    let years = today.getFullYear() - birthDate.getFullYear();
    let months = today.getMonth() - birthDate.getMonth();
    let days = today.getDate() - birthDate.getDate();

    if (days < 0) {
        months--;
        days += new Date(today.getFullYear(), today.getMonth(), 0).getDate();
    }

    if (months < 0) {
        years--;
        months += 12;
    }

    document.getElementById("displayAge").innerText =
        `${years} years, ${months} months, ${days} days`;
}