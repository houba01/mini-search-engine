
import { useState } from "react";
import "./App.css";

const SEARCH_MODES = [
  { id: "hybrid", label: "Hybrid", description: "Keyword + Semantic" },
  { id: "keyword", label: "Keyword", description: "Term matching" },
  { id: "semantic", label: "Semantic", description: "Meaning-based" },
  { id: "phrase", label: "Phrase", description: "Exact phrase" },
];

function App() {
  const [query, setQuery] = useState("");
  const [mode, setMode] = useState("hybrid");
  const [topK, setTopK] = useState(5);
  const [results, setResults] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [searched, setSearched] = useState(false);

  async function handleSearch(event) {
    event.preventDefault();

    if (!query.trim()) {
      setError("Please enter a search query.");
      return;
    }

    setLoading(true);
    setError("");
    setSearched(true);
    setResults([]);

    try {
      const response = await fetch("http://127.0.0.1:8000/search", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          query: query.trim(),
          search_type: mode,
          top_k: topK,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Search request failed.");
      }

      setResults(data.results || []);
    } catch (err) {
      setError(
        err.message.includes("Failed to fetch")
          ? "Cannot connect to the API. Make sure FastAPI is running."
          : err.message
      );
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="app">
      <header className="topbar">
        <a className="brand" href="/">
          <span className="brand-icon">N</span>
          <span>NEXUS<span className="brand-light"> SEARCH</span></span>
        </a>
        <div className="api-status">
          <span className="status-dot" />
          Python Search Engine
        </div>
      </header>

      <main className="main-content">
        <section className="hero">
          <div className="eyebrow">
            <span /> INTELLIGENT DOCUMENT RETRIEVAL
          </div>

          <h1>
            Find what matters.
            <br />
            <span>Understand more.</span>
          </h1>

          <p className="subtitle">
            Search across your documents using keywords, meaning,
            or a combination of both.
          </p>

          <form className="search-form" onSubmit={handleSearch}>
            <span className="search-icon">⌕</span>
            <input
              value={query}
              onChange={(e) => setQuery(e.target.value)}
              placeholder="Ask a question or enter keywords..."
              aria-label="Search query"
            />
            <button type="submit" disabled={loading}>
              {loading ? "Searching..." : "Search →"}
            </button>
          </form>

          <div className="search-options">
            <div className="mode-list">
              {SEARCH_MODES.map((item) => (
                <button
                  type="button"
                  key={item.id}
                  className={`mode-button ${mode === item.id ? "active" : ""}`}
                  onClick={() => setMode(item.id)}
                >
                  {item.label}
                </button>
              ))}
            </div>

            <label className="top-k-control">
              Results
              <select
                value={topK}
                onChange={(e) => setTopK(Number(e.target.value))}
              >
                <option value={3}>3</option>
                <option value={5}>5</option>
                <option value={10}>10</option>
              </select>
            </label>
          </div>
        </section>

        <section className="results-section">
          <div className="section-heading">
            <div>
              <div className="section-kicker">SEARCH OUTPUT</div>
              <h2>
                {loading
                  ? "Searching documents..."
                  : searched
                    ? "Search results"
                    : "Ready when you are"}
              </h2>
            </div>

            {searched && !loading && (
              <span className="result-count">
                {results.length} DOCUMENTS FOUND
              </span>
            )}
          </div>

          {loading && (
            <div className="message-card">
              <div className="loader" />
              Analyzing your documents...
            </div>
          )}

          {error && <div className="error-card">{error}</div>}

          {!searched && !loading && (
            <div className="empty-state">
              <div className="empty-icon">⌕</div>
              <h3>Your next discovery starts here.</h3>
              <p>Enter a query above to search your five text documents.</p>
            </div>
          )}

          {searched && !loading && !error && results.length === 0 && (
            <div className="empty-state">
              <h3>No results found</h3>
              <p>Try another query or change the search mode.</p>
            </div>
          )}

          <div className="results-list">
            {results.map((result, index) => (
              <article className="result-card" key={result.filename}>
                <div className="result-top">
                  <div className="result-identity">
                    <span className="result-number">
                      {String(index + 1).padStart(2, "0")}
                    </span>
                    <div>
                      <h3>{result.filename}</h3>
                      <span className="file-type">TEXT DOCUMENT</span>
                    </div>
                  </div>

                  <div className="score">
                    <span>SCORE</span>
                    <strong>{Number(result.score).toFixed(4)}</strong>
                  </div>
                </div>

                {result.match_count !== null &&
                  result.match_count !== undefined && (
                    <div className="match-count">
                      Exact phrase occurrences: {result.match_count}
                    </div>
                  )}

                {result.snippets?.length > 0 && (
                  <div className="snippets">
                    <div className="snippet-heading">RELEVANT SNIPPETS</div>
                    {result.snippets.map((snippet, i) => (
                      <div className="snippet" key={i}>
                        <span className="line-number">
                          Line {snippet.line_number}
                        </span>
                        <p>{snippet.text}</p>
                      </div>
                    ))}
                  </div>
                )}
              </article>
            ))}
          </div>
        </section>

        <footer>
          <span>NEXUS SEARCH</span>
          <span>Powered by Python · FastAPI · React</span>
        </footer>
      </main>
    </div>
  );
}

export default App;
