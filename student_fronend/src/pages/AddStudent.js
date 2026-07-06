import { useState } from "react";
import API from "../services/api";

function AddStudent() {
    const [student, setStudent] = useState({
        name: "",
        age: "",
        course: "",
        email: ""
    });

    const handleChange = (e) => {
        setStudent({ ...student, [e.target.name]: e.target.value });
    };

    const addStudent = async () => {
        await API.post("/students/", student);
        alert("Student Added");
    };

    return (
        <div>
            <h2>Add Student</h2>

            <input name="name" placeholder="Name" onChange={handleChange} />
            <input name="age" placeholder="Age" onChange={handleChange} />
            <input name="course" placeholder="Course" onChange={handleChange} />
            <input name="email" placeholder="Email" onChange={handleChange} />

            <button onClick={addStudent}>Add</button>
        </div>
    );
}

export default AddStudent;