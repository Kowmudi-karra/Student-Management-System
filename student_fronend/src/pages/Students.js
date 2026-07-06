import { useEffect, useState } from "react";
import API from "../services/api";

function Students() {
    const [students, setStudents] = useState([]);

    useEffect(() => {
        loadStudents();
    }, []);

    const loadStudents = async () => {
        const res = await API.get("/students/");
        setStudents(res.data);
    };

    return (
        <div>
            <h2>Students List</h2>

            {students.map((s) => (
                <div key={s.id}>
                    <h4>{s.name}</h4>
                    <p>{s.course}</p>
                </div>
            ))}
        </div>
    );
}

export default Students;