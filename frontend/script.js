function addStudent() {
  let name = document.getElementById("name").value;
  let age = document.getElementById("age").value;
  let course = document.getElementById("course").value;

  let list = document.getElementById("studentList");

  let li = document.createElement("li");
  li.innerText = `${name} | ${age} | ${course}`;

  list.appendChild(li);

  // clear inputs
  document.getElementById("name").value = "";
  document.getElementById("age").value = "";
  document.getElementById("course").value = "";
}