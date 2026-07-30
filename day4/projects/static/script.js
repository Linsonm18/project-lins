function sendMessage() {
    let message = document.getElementById("message").value;

    fetch("/chat", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            message: message
        })
    })
    .then(response => response.json())
    .then(data => {
        if (data.response) {
            alert(data.response);
        } else {
            alert(data.error);
        }
    })
    .catch(error => {
        console.error(error);
        alert("Something went wrong!");
    });
}