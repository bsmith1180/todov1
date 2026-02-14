import { useState } from "react";

function App() {
  const [token, setToken] = useState(null);

  return (
    <div className="container">
      <h1>Todo App</h1>
      {!token ? (
        <Login onLogin={setToken} />
      ) : (
        <TodoList token={token} />
      )}
    </div>
  );
}

export default App;
