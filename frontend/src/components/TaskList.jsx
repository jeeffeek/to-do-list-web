const API_URL = "http://localhost:8000/api/v1/tasks";

export default function TaskList({ tasks, onUpdate }) {
  async function toggleStatus(task) {
    await fetch(`${API_URL}/${task.id}`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        ...task,
        status: task.status === "pendente" ? "concluida" : "pendente",
      }),
    });
    onUpdate();
  }

  async function deleteTask(id) {
    await fetch(`${API_URL}/${id}`, {
      method: "DELETE",
    });
    onUpdate();
  }

  return (
    <ul>
      {tasks.map((task) => (
        <li key={task.id} style={{ marginBottom: 16 }}>
          <strong>{task.titulo}</strong> — {task.status}
          <br />

          <p style={{ margin: "4px 0" }}>
            {task.descricao}
          </p>

          <small style={{ color: "#666" }}>
            Criado em:{" "}
            {new Date(task.data_criacao).toLocaleString()}
          </small>

          <div style={{ marginTop: 8 }}>
            <button onClick={() => toggleStatus(task)}>
              Alternar Status
            </button>{" "}
            <button onClick={() => deleteTask(task.id)}>
              Deletar
            </button>
          </div>
        </li>
      ))}
    </ul>
  );
}
