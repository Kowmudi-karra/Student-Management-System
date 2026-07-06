import { useState } from "react";
import API from "../services/api";

function EditStudent() {
    const [id, setId] = useState("");
    const [data, setData] = useState({});

    const handleChange = (e) => {
        setData({ ...data, [e.target.name]: e.target.value });
    };

    const updateStudent = async () => {
        await API.put(`/students/${id}`, data);
        alert("Updated");
    };

    return (
        <div>
            <h2>Edit Student</h2>

            <input placeholder="Student ID" onChange={(e) => setId(e.target.value)} />

            <input name="name" placeholder="Name" onChange={handleChange} />
            <input name="age" placeholder="Age" onChange={handleChange} />
            <input name="course" placeholder="Course" onChange={handleChange} />
            <input name="email" placeholder="Email" onChange={handleChange} />

            <button onClick={updateStudent}>Update</button>
        </div>
    );
}

export default EditStudent;