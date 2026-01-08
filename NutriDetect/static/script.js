function fill(text){
    document.getElementById("condition").value = text;
}

function predict(){
    let condition = document.getElementById("condition").value.trim();
    if(!condition){
        alert("Please enter symptoms");
        return;
    }

    fetch("/predict",{
        method:"POST",
        headers:{ "Content-Type":"application/json" },
        body: JSON.stringify({ condition })
    })
    .then(res=>res.json())
    .then(data=>{
        let out=document.getElementById("output");
        out.innerHTML="";

        if(data.error){
            out.innerHTML=`<p class="error">${data.error}</p>`;
            return;
        }
        function fill(text) {
    document.getElementById("condition").value = text;
    document.getElementById("suggestionBox").classList.add("hidden");
}

function toggleSuggestions() {
    document.getElementById("suggestionBox").classList.toggle("hidden");
}

        out.innerHTML=`
        <div class="card">
            <img src="/static/images/${data.image}">
            <div>
                <h2>${data.vitamin}</h2>
                <p><b>Description:</b> ${data.description}</p>
                <p><b>Symptoms:</b> ${data.symptoms}</p>
                <p><b>Foods:</b> ${data.foods.join(", ")}</p>
                <p><b>Guideline:</b> ${data.guideline}</p>
            </div>
        </div>`;
    });
}
