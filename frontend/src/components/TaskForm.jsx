import { useState } from "react";

export default function TaskForm({ onSubmit }) {
  const [titulo, setTitulo] = useState("");
  const [descricao, setDescricao] = useState("");

  const handleSubmit = (e) => {
    e.preventDefault();
    if (!titulo || !descricao) return;

    onSubmit({ titulo, descricao });
    setTitulo("");
    setDescricao("");
  };

  return (
    <form onSubmit={handleSubmit} style={{ marginBottom: 20 }}>
      <input
        placeholder="Título"
        value={titulo}
        onChange={(e) => setTitulo(e.target.value)}
        style={{ width: "100%", marginBottom: 8 }}
      />
      <textarea
        placeholder="Descrição"
        value={descricao}
        onChange={(e) => setDescricao(e.target.value)}
        style={{ width: "100%", marginBottom: 8 }}
      />
      <button type="submit">Adicionar</button>
    </form>
  );
}
