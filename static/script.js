const form = document.getElementById("add_form");
const newname = document.getElementById("taskname");
const newdescription = document.getElementById("taskdescription");

const tbody = document.getElementById("task_rows")

async function get_active_tasks() {
    let r = await fetch("/tasks");
    let tasks = await r.json();
    return tasks;
}

async function load_tasks(){
    let tasks = await get_active_tasks();
    for (const task of tasks){
        const row = tbody.insertRow();
        row.insertCell().textContent = task[1];
        row.insertCell().textContent = task[2];
        row.insertCell().textContent = task[3];
    };
}

load_tasks()

//submit button is pressed
form.addEventListener("submit", (e) => {
    e.preventDefault();
    let name = newname.value;
    let description = newdescription.value;
});