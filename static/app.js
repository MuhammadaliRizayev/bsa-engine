async function calculate() {

    const height = document.getElementById("height").value
    const weight = document.getElementById("weight").value

    const response = await fetch("/bsa", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            height,
            weight
        })
    })

    const data = await response.json()

    document.getElementById("result").innerHTML =
        "Your BSA: <b>" + data.bsa + "</b>"
}