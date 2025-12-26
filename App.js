import { useState } from "react";

function App() {
  const [text, setText] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const submitData = async () => {
    setLoading(true);

    const response = await fetch(
      "http://127.0.0.1:8000/submit?text=" + text,
      { method: "POST" }
    );

    const data = await response.json();
    setResult(data);
    setLoading(false);
  };

  return (
    <div style={{ padding: 40 }}>
      <h2>Maketronics Operational Insight System</h2>

      <textarea
        rows="4"
        cols="60"
        placeholder="Enter unstructured operational input"
        onChange={(e) => setText(e.target.value)}
      />

      <br /><br />
      <button onClick={submitData}>Analyze</button>

      {loading && <p>Processing...</p>}

      {result && (
        <div>
          <h3>Processed Insight</h3>
          <p><b>Category:</b> {result.category}</p>
          <p><b>Tags:</b> {result.tags}</p>
        </div>
      )}
    </div>
  );
}

export default App;
