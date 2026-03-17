function loadEvents(){

fetch("http://127.0.0.1:5000/events")
.then(res=>res.json())
.then(data=>{

let list=document.getElementById("events")
list.innerHTML=""

data.forEach(e=>{

let li=document.createElement("li")
li.innerText=e.type

list.appendChild(li)

})

})

}

setInterval(loadEvents,2000)