import { useEffect, useState } from "react";
import API from "../api";
import { useNavigate } from "react-router-dom";

export default function Dashboard() {
  const [users, setUsers] = useState([]);
  const navigate = useNavigate();

  useEffect(() => {
    API.get("users/")
      .then((res) => setUsers(res.data))
      .catch(() => {
        navigate("/login"); // redirect if unauthorized
      });
  }, []);

  return (
    <div className="p-8">
      <h1 className="text-2xl font-bold mb-4">Dashboard</h1>
      {users.length ? (
        <ul className="space-y-2">
          {users.map((u) => (
            <li key={u.id} className="p-3 bg-gray-100 rounded">{u.username} ({u.role})</li>
          ))}
        </ul>
      ) : (
        <p>No users found</p>
      )}
    </div>
  );
}
