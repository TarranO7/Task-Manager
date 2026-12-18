const form = document.getElementById("add_form");
const newname = document.getElementById("taskname");
const newdescription = document.getElementById("taskdescription");

const tbody = document.getElementById("task_rows");

async function get_active_tasks() {
    let r = await fetch("/tasks");
    let tasks = await r.json();
    return tasks;
};

async function load_tasks(){
    tbody.innerHTML = "";
    let tasks = await get_active_tasks();
    for (const task of tasks){
        const row = tbody.insertRow();
        row.dataset.id = task[0];
        row.insertCell().textContent = task[1];
        row.insertCell().textContent = task[2];
        row.insertCell().textContent = task[3];
    };
};

async function add_task(name,description){  
    const r = await fetch("/tasks/add", {method:"POST",
        headers: {"Content-Type":"application/json"},
        body:JSON.stringify({
            name: name, description: description})});
        if (r.ok){
            form.reset();
            load_tasks()
        }
}

load_tasks();

async function edit_task(id, column, value) {
    const r = await fetch(`/tasks/${id}`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ column: column, value: value}),
    });
    if (r.ok) load_tasks();
}

//submit button is pressed
form.addEventListener("submit", (e) => {
    e.preventDefault();
    let name = newname.value;
    let description = newdescription.value;
    add_task(name,description);
});

const columns = ["name", "description", "date_created"];
tbody.addEventListener("click", (e) => {
    let cell = e.target.closest("td");
    if (!cell) {
        return;    
    };
    let column = columns[cell.cellIndex];
    if (column == "date_created") return;
    let newval = prompt(`Enter the new ${column} to replace ${cell.textContent}`);
    if (!newval) return;
    let id = cell.parentElement.dataset.id;
    edit_task(id,column,newval);
})