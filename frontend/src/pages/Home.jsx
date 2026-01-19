import { useEffect, useState } from "react";
import TaskForm from "../components/TaskForm";
import TaskList from "../components/TaskList";

const API_URL = "http://localhost:8000/api/v1/tasks";

export default function Home() {
  const [tasks, setTasks] = useState([]);

  async function loadTasks() {
    const response = await fetch(API_URL);
    const data = await response.json();
    setTasks(data);
  }

  async function createTask(task) {
    await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        ...task,
        status: "pendente",
      }),
    });

    loadTasks();
  }

  useEffect(() => {
    loadTasks();
  }, []);

  return (
    <div style={{ maxWidth: 600, margin: "40px auto" }}>
      <h1>To-do List</h1>

      <TaskForm onSubmit={createTask} />

      <TaskList tasks={tasks} onUpdate={loadTasks} />
    </div>
  );
}
